"""Збирає обидва образи та публікує їх у Docker Hub.

Перед запуском: docker login
Запуск: python3 publish.py DOCKERHUB_USER
"""
import subprocess
import sys

PROJECTS = {"lifedays": "task2-lifedays", "nature-app": "task3-nature"}

if len(sys.argv) != 2:
    sys.exit(__doc__)

for name, folder in PROJECTS.items():
    image = f"{sys.argv[1]}/{name}:1.0"
    subprocess.run(["docker", "build", "-t", image, folder], check=True)
    subprocess.run(["docker", "push", image], check=True)
    print(f"https://hub.docker.com/r/{sys.argv[1]}/{name}")
