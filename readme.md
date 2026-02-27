# Mini VCS

A simple version control system written in Python, similar to a lightweight Git.

## Features

- `init` - Initialize a VCS repository
- `add` - Stage files for commit
- `commit` - Create a commit with a message
- `log` - Show commit history
- `status` - Show working tree status
- `checkout` - Switch to a specific commit

## Prerequisites

- Python 3.x installed on your system

## Installation

### Windows (using setup script)

1. Download or clone the project
2. Run `setup.bat` to add `myvcs` to your system PATH
3. Restart your terminal
4. Verify installation:
   ```
   myvcs --help
   ```

### Manual Setup

If you prefer not to use the setup script, you can run commands directly:

```
python myvcs.py <command> [options]
```

## Usage

### Initialize a repository

```
myvcs init
```

This creates a `.vcs` directory in your current folder.

### Stage files

```
myvcs add <file1> <file2> ...
myvcs add .          # Stage all files in current directory
```

### Create a commit

```
myvcs commit -m "Your commit message"
```

### View commit history

```
myvcs log
```

### Check working tree status

```
myvcs status
```

### Checkout a commit

```
myvcs checkout <commit-hash>
```

Use `myvcs log` to see available commit hashes.

## License

MIT
