#!/usr/bin/env python3
"""Helper: reads JSON from a file and calls prototype_agent.py update-experiment-results"""
import sys, json, subprocess, os

exp_id = sys.argv[1]
json_file = sys.argv[2]

with open(json_file, 'r', encoding='utf-8') as f:
    json_str = f.read()

# Validate JSON
data = json.loads(json_str)

# Call prototype_agent.py directly via psql
env_file = '/home/ubuntu/shared/.env'
env = os.environ.copy()
with open(env_file) as f2:
    for line in f2:
        line = line.strip()
        if line and not line.startswith('#') and '=' in line:
            k, v = line.split('=', 1)
            env[k.strip()] = v.strip().strip('"').strip("'")

result = subprocess.run(
    ['python3', '/home/ubuntu/shared/prototype_agent.py', 'update-experiment-results', exp_id, json_str],
    env=env, capture_output=True, text=True
)
print("STDOUT:", result.stdout)
print("STDERR:", result.stderr)
print("Return code:", result.returncode)
