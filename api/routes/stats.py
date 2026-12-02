import time

from aiohttp import web

from api.keys import BOT
from api.middleware import stats
from api.responses import json_error
from utils.memory import format_uptime

routes = web.RouteTableDef()


@routes.get("/stats")
@stats
async def get_stats(request: web.Request) -> web.Response:
    """Bot uptime and server count. Reachable with BOT_API_STATS_KEY or BOT_API_KEY."""
    bot = request.app[BOT]
    if not bot.is_ready():
        return json_error(503, "Bot not ready")

    seconds = max(0, int(time.time() - bot.start_time))
    return web.json_response(
        {
            "uptimeSeconds": seconds,
            "uptime": format_uptime(seconds),
            "serverCount": len(bot.guilds),
        }
    )
