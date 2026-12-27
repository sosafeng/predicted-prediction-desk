import json, shutil, os
# Strategy: buy high-probability binary contracts resolving within days
# (e.g. "X out by Dec 31" NO) in small paper notionals, tagged mf1.<commit8>.<n>.
# Live trading runs via predicted.gg API with key from env PREDICTED_API_KEY (never committed).
def main():
    os.makedirs('/output', exist_ok=True)
    if os.path.exists('PREDICTED.json'):
        shutil.copy('PREDICTED.json','/output/PREDICTED.json')
if __name__=='__main__':
    main()
