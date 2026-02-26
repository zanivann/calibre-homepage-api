# Calibre Stats API for Homepage Dashboard

A lightweight Calibre interface plugin that exposes a local JSON API. It allows you to display your library statistics (total books, authors, and reading progress) on self-hosted dashboards like [Homepage](https://gethomepage.dev).

## 🚀 Features

- **Dashboard Integration**: Specifically designed for Homepage's `customapi` widget.
- **Custom Column Support**: Tracks reading progress using Calibre custom columns (e.g., KOReader sync status).
- **CORS Enabled**: Pre-configured headers to avoid Cross-Origin blocks.
- **Docker Ready**: Built to run inside containers on a homelab environment (Raspberry Pi/x86).

## 📂 Project Structure

- `__init__.py`: Metadata and plugin initialization.
- `action.py`: Handles the UI action and starts the background server thread.
- `server.py`: The HTTP server logic that queries the Calibre database.
- `plugin-import-name-homepage_api.txt`: **Critical** empty file that enables multi-file imports in Calibre.

## 🛠 Installation

### 1. Build the Plugin
Zip the contents of the repository (ensure the files are in the root of the ZIP, not inside a subfolder):

```bash
zip homepage_api.zip __init__.py action.py server.py plugin-import-name-homepage_api.txt
````
### 2. Install in Calibre
1. Open the Calibre GUI (or Web UI).
2. Go to **Preferences** > **Advanced** > **Plugins**.
3. Click **Load plugin from file** and select your `homepage_api.zip`.
4. Restart Calibre to initialize the API server.



### 🐳 Docker Setup
If running Calibre in Docker, remember to expose port **8099** in your configuration to allow external requests to reach the plugin:

```yaml
services:
  calibre:
    image: lscr.io/linuxserver/calibre:latest
    ports:
      - "8080:8080" # Web UI
      - "8099:8099" # Stats API Port
```
### 📊 API Usage

The API will be available at: http://<your-server-ip>:8099/api/stats

## Sample Response:
```
{
  "total_livros": 56,
  "total_autores": 55,
  "lidos": 12,
  "nao_lidos": 44
}
```
### 🏠 Homepage Widget Configuration

Add the following to your services.yaml to display the data:
```
- Calibre:
    icon: calibre
    href: [https://your-calibre-domain.com](https://your-calibre-domain.com)
    widget:
        type: customapi
        url: [http://192.168.](http://192.168.)x.x:8099/api/stats
        refreshInterval: 60000
        mappings:
          - field: total_livros
            label: Books
          - field: lidos
            label: Read
          - field: total_autores
            label: Authors
```
### ⚙️ Customization

By default, the plugin looks for a custom column named #ko_statusbool (commonly used by KOReader Sync users) to count read books.

To use a different column, find your column's Lookup Name in Calibre (Preferences > Add your own columns) and update the server.py file:
```
# The lookup name MUST start with '#'
coluna_lido = '#your_column_lookup_name'
```