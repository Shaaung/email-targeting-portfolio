"""Get the original MineThatData CSV and verify it before saving it locally."""
from pathlib import Path
from hashlib import sha256
from urllib.request import urlopen

NAME = "Kevin_Hillstrom_MineThatData_E-MailAnalytics_DataMiningChallenge_2008.03.20.csv"
SOURCE = "http://www.minethatdata.com/" + NAME
EXPECTED = "0e5893329d8b93cefecc571777672028290ab69865718020c78c7284f291aece"
path = Path(__file__).resolve().parent / "data" / NAME

if __name__ == "__main__":
    path.parent.mkdir(exist_ok=True)
    if path.exists():
        content = path.read_bytes()
    else:
        with urlopen(SOURCE, timeout=120) as response:
            content = response.read(5_000_000)
    if sha256(content).hexdigest() != EXPECTED:
        raise ValueError("Unexpected CSV checksum. Check the original MineThatData source.")
    if not path.exists():
        path.write_bytes(content)
    print(f"Verified {NAME} ({len(content):,} bytes)")
