"""Decupagem vertical dos 3 Shorts do EP001 (cada um com narração própria, independente do vídeo longo)."""
import json, os
V = "04_VISUALS/vertical/"; C = "04_VISUALS/cenas/"
def S(at, img, motion="zoom_in", trans="cut", sfx=None, offset=0, vfit=None):
    d = {"at": list(at), "img": (V + img + ".svg") if img.startswith("v") else (C + img + ".svg"), "motion": motion, "trans": trans}
    if sfx: d["sfx"] = sfx
    if offset: d["offset"] = offset
    if vfit: d["vfit"] = vfit
    return d
base = {"w": 1080, "h": 1920, "music_db": -15, "tail": 1.2, "burn_subs": True, "sfx_dir": "03_AUDIO",
        "spelling": {"Méc Dónalds": "McDonald's", "Méc Dónald": "McDonald", "Rêi Cróc": "Ray Kroc", "Ríchard": "Richard", "Morís": "Maurice", "róialtis": "royalties", "róialti": "royalty"}}
shorts = {
 "short01": [S((0,0),"v01-hamburguer","push:0.5,0.47",sfx="riser"), S((0,1),"v02-dois-tercos","hold",sfx="hit"),
             S((1,0),"v03-95","zoom_in"), S((1,0),"v03-95","detail:0.5,0.75",offset=3.2),
             S((1,1),"v04-predio-chave","push:0.55,0.52"), S((2,0),"v05-duas-contas","zoom_in",trans="fade"),
             S((2,0),"v05-duas-contas","push:0.5,0.66",offset=3.0), S((2,1),"v05-duas-contas","detail:0.5,0.62"),
             S((3,0),"v06-barras","push:0.67,0.62",trans="wiperight"), S((3,1),"v06-barras","push:0.33,0.5",sfx="tick"),
             S((4,0),"v01-hamburguer","zoom_out"), S((4,1),"v07-chave","hold",sfx="hit"), S((5,0),"v15-canal","zoom_in",trans="fade")],
 "short02": [S((0,0),"v01-hamburguer","push:0.5,0.47",sfx="riser"), S((1,0),"v08-irmaos","pan_down"),
             S((1,0),"v08-irmaos","push:0.5,0.62",offset=4.4), S((2,0),"v17-vendedor","zoom_in"),
             S((2,0),"v16-milkshakes","pan_down",offset=4.3), S((3,0),"v09-1961","zoom_in",sfx="hit"),
             S((4,0),"v10-45mil","zoom_out",trans="fade"), S((5,0),"v01-hamburguer","zoom_in")],
 "short03": [S((0,0),"v11-arcos","push:0.5,0.45",sfx="riser"), S((1,0),"v11-arcos","zoom_out"),
             S((2,0),"v12-21","zoom_in",trans="fade"), S((2,0),"v12-21","push:0.5,0.7",offset=3.8),
             S((2,1),"v12-21","push:0.5,0.73",sfx="tick"), S((3,0),"v05-duas-contas","push:0.63,0.63"),
             S((3,1),"v13-273","zoom_in",sfx="hit"), S((4,0),"v14-marca-operacao","push:0.5,0.42"), S((4,1),"v14-marca-operacao","push:0.5,0.6")],
}
here = os.path.dirname(os.path.abspath(__file__))
for k, shots in shorts.items():
    sp = dict(base, timing=f"03_AUDIO/{k}/timing.json", audio=f"03_AUDIO/{k}/narracao.wav", music=f"03_AUDIO/{k}/trilha.wav",
              out=f"08_FINAL/shorts/EP001-{k}", shots=shots)
    json.dump(sp, open(os.path.join(here, f"{k}_spec.json"), "w"), ensure_ascii=False, indent=1)
print("ok", len(shorts))
