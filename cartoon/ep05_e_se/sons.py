"""Sons do EP04: os mesmos do EP03 (hélice, vento, sino, papel, moeda, trem)."""
import importlib.util, os
_s = importlib.util.spec_from_file_location("sons3", os.path.dirname(os.path.abspath(__file__)) + "/../ep03_cafe/sons.py"); S3 = importlib.util.module_from_spec(_s); _s.loader.exec_module(S3); globals().update({k: v for k, v in vars(S3).items() if not k.startswith("__")})
