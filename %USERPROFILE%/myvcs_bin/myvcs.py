#!/usr/bin/env python3
import sys
from pathlib import Path

script_dir = Path(__file__).parent.resolve()
if str(script_dir) not in sys.path:
    sys.path.insert(0, str(script_dir))

import argparse
from vcs.commands import init, add, commit, log, status, checkout


def main():
    parser = argparse.ArgumentParser(description="Mini VCS - A simple version control system")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    init_parser = subparsers.add_parser("init", help="Initialize a VCS repository")
    
    add_parser = subparsers.add_parser("add", help="Stage files")
    add_parser.add_argument("files", nargs="+", help="Files to stage")
    
    commit_parser = subparsers.add_parser("commit", help="Create a commit")
    commit_parser.add_argument("-m", "--message", required=True, help="Commit message")
    
    subparsers.add_parser("log", help="Show commit history")
    
    subparsers.add_parser("status", help="Show working tree status")
    
    checkout_parser = subparsers.add_parser("checkout", help="Checkout a commit")
    checkout_parser.add_argument("commit", help="Commit hash")
    
    args = parser.parse_args()
    
    if args.command == "init":
        init.run_init()
    elif args.command == "add":
        add.run_add(args.files)
    elif args.command == "commit":
        commit.run_commit(args.message)
    elif args.command == "log":
        log.run_log()
    elif args.command == "status":
        status.run_status()
    elif args.command == "checkout":
        checkout.run_checkout(args.commit)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
