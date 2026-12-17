import argparse
from badges.fetch import merged_count
from badges.report import line

def main(argv=None):
    p = argparse.ArgumentParser(prog='badges', description='GitHub achievement progress')
    p.add_argument('user')
    user = p.parse_args(argv).user
    print(line('pull-shark', merged_count(user)))

if __name__ == '__main__':
    main()
