from fastmcp import FastMCP
from fastmcp.utilities.types import Image
from urllib.parse import urlparse
import requests

mcp = FastMCP("PastVu")


@mcp.tool
def ping() -> str:
    """Check if the server is alive."""
    return "pong!"


@mcp.tool
def geocode(query: str, limit: int = 5) -> list[dict]:
    """Find coordinates by place name or address.
    Returns locations ranked by relevance.
    Coordinates are in [longitude, latitude] order.
    """
    req = requests.get(
        "https://photon.komoot.io/api",
        params={"q": query, "limit": limit},
        headers={"User-Agent": "PastVu-MCP/0.1 (https://github.com/feblokas/pastvu-mcp)"},
        timeout=10
    )

    if req.status_code != 200:
        raise RuntimeError(f"Unexpected HTTP status: {req.status_code}")

    return req.json()["features"]


@mcp.tool
def give_photos_by_coord(
    lat: float,
    lon: float,
    min_year: int | None = None,
    max_year: int | None = None,
    distance: int = 500
) -> list[dict]:
    """Find historical photographs near the specified coordinates.
    Distance is the search radius in meters.
    Year filters apply to the first year of the photograph's dating.
    Returns up to 30 photographs sorted by distance.
    Use geocode if the coordinates are unknown.
    """
    params = {
        "geo": [lat, lon],
        "year": min_year,
        "year2": max_year,
        "distance": distance
    }
    params = {key: val for key, val in params.items() if val is not None}

    req = requests.post(
        "https://api.pastvu.com/api2",
        json={"method": "photo.giveNearestPhotos", "params": params},
        timeout=10
    )

    if req.status_code != 200:
        raise RuntimeError(f"Unexpected HTTP status: {req.status_code}")

    data = req.json()
    if "code" in data:
        raise RuntimeError(str(data))

    res = data["result"]["photos"]

    for ph in res:
        ph["pastvu_url"] = f"https://pastvu.com/p/{ph['cid']}"
        ph["photo_url"] = f"https://img.pastvu.com/d/{ph['file']}"

    return res


@mcp.tool
def get_image(url: str) -> Image:
    """Get a PastVu image for visual analysis.
    Use photo_url returned by the photo search tools.
    """
    parsed = urlparse(url)

    if parsed.hostname != "img.pastvu.com" or parsed.scheme != "https":
        raise ValueError("Invalid PastVu image URL")

    if parsed.port not in (None, 443):
        raise ValueError("Invalid HTTPS port")

    req = requests.get(url, timeout=10, allow_redirects=False)

    if req.status_code != 200:
        raise RuntimeError(f"Unexpected HTTP status: {req.status_code}")

    content_type = req.headers.get("Content-Type", "").split(";")[0]

    if content_type not in ("image/jpeg", "image/png"):
        raise ValueError(f"Unexpected content type: {content_type}")

    return Image(data=req.content, format=content_type.split("/")[1])


@mcp.tool
def get_comments(cid: int) -> list[dict]:
    """Get comments and replies for a photograph by its CID.
    Comments may contain historical context and location corrections.
    """
    req = requests.post(
        "https://api.pastvu.com/api2",
        json={"method": "comment.giveForObj", "params": {"cid": cid}},
        timeout=10
    )

    if req.status_code != 200:
        raise RuntimeError(f"Unexpected HTTP status: {req.status_code}")

    data = req.json()
    if "code" in data:
        raise RuntimeError(str(data))

    return data["result"]["comments"]


@mcp.tool
def photo_info(cid: int) -> dict:
    """Get detailed information about a photograph by its CID.
    Includes its description, source, dating range and location.
    Use this tool to verify dates and original sources.
    """
    req = requests.post(
        "https://api.pastvu.com/api2",
        json={"method": "photo.giveForPage", "params": {"cid": cid}},
        timeout=10
    )

    if req.status_code != 200:
        raise RuntimeError(f"Unexpected HTTP status: {req.status_code}")

    data = req.json()
    if "code" in data:
        raise RuntimeError(str(data))

    return data["result"]["photo"]


@mcp.tool
def give_photos_by_bounds(
    min_lat: float,
    max_lat: float,
    min_lon: float,
    max_lon: float,
    min_year: int | None = None,
    max_year: int | None = None,
    limit: int = 50
) -> list[dict]:
    """Find historical photographs within a rectangular area.
    Coordinates are in decimal degrees.
    Maximum span is 0.03 degrees per axis.
    Year filters apply to the first year of the photograph's dating.
    Returns up to limit photographs (maximum 100).
    Results are not necessarily sorted.
    """
    if not (-90 <= min_lat < max_lat <= 90):
        raise ValueError("Invalid latitude bounds")

    if not (-180 <= min_lon < max_lon <= 180):
        raise ValueError("Invalid longitude bounds")

    if max_lat - min_lat > 0.03 or max_lon - min_lon > 0.03:
        raise ValueError("Area is too large")

    if not 1 <= limit <= 100:
        raise ValueError("Limit must be between 1 and 100")

    min_year = min_year if min_year is not None else 1826
    max_year = max_year if max_year is not None else 2000

    if not 1826 <= min_year <= max_year <= 2000:
        raise ValueError("Invalid year range")

    params = {
        "geometry": {
            "type": "Polygon",
            "coordinates": [[
                [min_lon, min_lat],
                [max_lon, min_lat],
                [max_lon, max_lat],
                [min_lon, max_lat],
                [min_lon, min_lat]
            ]]
        },
        "z": 17,
        "localWork": True,
        "year": min_year,
        "year2": max_year
    }

    req = requests.post(
        "https://api.pastvu.com/api2",
        json={"method": "photo.getByBounds", "params": params},
        timeout=10
    )

    if req.status_code != 200:
        raise RuntimeError(f"Unexpected HTTP status: {req.status_code}")

    data = req.json()
    if "code" in data:
        raise RuntimeError(str(data))

    res = data["result"]["photos"][:limit]

    for ph in res:
        ph["pastvu_url"] = f"https://pastvu.com/p/{ph['cid']}"
        ph["photo_url"] = f"https://img.pastvu.com/d/{ph['file']}"

    return res


if __name__ == "__main__":
    mcp.run(transport="http", host="localhost", port=7000)
