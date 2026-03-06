# Flask Web App Starter

A Flask starter template as per [these docs](https://flask.palletsprojects.com/en/3.0.x/quickstart/#a-minimal-application).

## Getting Started

Previews should run automatically when starting a workspace.

### Running the Server

To run the Flask development server, either use the `web` preview task, or run the following command in the terminal:

```bash
source .venv/bin/activate
bash devserver.sh
```

This will start the server on the port configured for the preview panel.

### Project Structure

- `main.py`: The main entry point of the application.
- `devserver.sh`: A shell script to run the Flask development server.
- `requirements.txt`: A list of Python dependencies for the project.
- `src/index.html`: A sample HTML file.
- `README.md`: This file.
- `.idx/`: IDX configuration files.
  - `dev.nix`: The Nix environment configuration.
  - `airules.md`: AI rules for the project.
