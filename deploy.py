import subprocess
import os
from dotenv import load_dotenv

load_dotenv()

HOST = os.getenv("EC2_HOST")
USER = os.getenv("EC2_USER")
KEY = os.getenv("EC2_key")
REMOTE_DIR = os.getenv("APP_DIR")

def run(cmd):
    print(f"\n& {cmd}")
    subprocess.run(cmd,shell=True,check=True)

def deploy():
    run(f'ssh -i {KEY} {USER}@{HOST} "mkdir -p {REMOTE_DIR}"')

    run(
        f'scp -i {KEY} -r ./project/* '
        f'{USER}@{HOST}:{REMOTE_DIR}/'
    )

    remote_cmd =(
    f"cd {REMOTE_DIR} && "
    f"sudo docker build -t project . && "
    f"sudo docker rm -f myapp 2>/dev/null || true; "
    f"sudo docker run -d -p 5000:5000 project"
    )

    run(f'ssh -i {KEY} {USER}@{HOST} "{remote_cmd}"')

    print("\nDeploy complete")

if __name__ == "__main__":
    deploy()