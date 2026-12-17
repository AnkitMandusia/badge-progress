import re

def merged_prs(user):
    if not re.fullmatch(r'[A-Za-z0-9-]{1,39}', user):
        raise ValueError('invalid GitHub user name')
    return f'search/issues?q=author:{user}+type:pr+is:merged+is:public'
