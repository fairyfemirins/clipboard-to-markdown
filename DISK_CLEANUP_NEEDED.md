# Disk Cleanup Required

The `venv` directory was accidentally committed to the Git repository. To clean up:

1. Run the following commands:
   ```bash
   rm -rf venv
   git rm -r --cached venv
   git add .gitignore
   git commit -m "Remove venv from Git and add .gitignore"
   ```

2. Push the changes to GitHub.