import subprocess
from badges.queries import merged_prs

def merged_count(user, run=subprocess.check_output):
    return int(run(['gh', 'api', merged_prs(user), '--jq', '.total_count'], text=True))
