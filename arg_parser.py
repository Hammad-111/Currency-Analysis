import argparse


class ArgParser:
    def __init__(self):
        self.parser = argparse.ArgumentParser(description="Currency analysis")
        self.parser.add_argument("-n", "--days", type=int, required=True)
        self.parser.add_argument("-b", "--base", default="usd")
        self.parser.add_argument("--short", type=int, default=3)
        self.parser.add_argument("--long", type=int, default=7)
        self.parser.add_argument("-o", "--output", default="output")

    def parse(self):
        args = self.parser.parse_args()
        if args.days < 2:
            self.parser.error("days must be at least 2 days ")
        args.base = args.base.lower()
        return args
