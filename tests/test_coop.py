import threading

from assisted_btd6.coop.client import CoopClient
from assisted_btd6.coop.server import serve
from assisted_btd6.models import Hud


def test_two_players_share_through_coordinator(tmp_path):
    server = serve("127.0.0.1", 0, tmp_path / "team.json")
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{server.server_address[1]}"
    try:
        pc = CoopClient(url, "pc")
        laptop = CoopClient(url, "laptop")
        pc.report(12, Hud(cash=3000, lives=150), ["dart at H4, upgrades 0-2-0"])
        laptop.report(12, Hud(cash=200, lives=140), [])
        req = laptop.ask(500, "need camo detection for round 24")
        assert pc.waiting_on() and not laptop.waiting_on()
        assert "Request R1 from laptop: $500" in pc.describe()
        pc.resolve(req["id"], "sent", "shared in game")
        assert not pc.waiting_on()
        assert (tmp_path / "team.json").exists()
    finally:
        server.shutdown()
