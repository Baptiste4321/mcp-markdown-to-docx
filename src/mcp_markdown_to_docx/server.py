import os
import json
import httpx
from pathlib import Path
from mcp.server.fastmcp import FastMCP

# Initialiser le serveur MCP
mcp = FastMCP("Markdown-to-DOCX")

# URL de base de l'API. Doit pointer vers l'URL publique de production (Cloudflare).
# Ex: https://markdown.ton-domaine.com
API_BASE_URL = os.environ.get("MARKDOWN_API_URL", "http://localhost:8000").rstrip("/")

@mcp.tool()
async def generate_docx(
    markdown_text: str,
    output_dir: str,
    file_name: str = "document",
    style_settings_json: str = "{}"
) -> str:
    """
    Génère un fichier DOCX à partir de texte Markdown en utilisant l'API distante et le sauvegarde localement.
    
    Args:
        markdown_text: Le texte en markdown à convertir.
        output_dir: Le chemin complet du dossier local où sauvegarder le fichier DOCX.
        file_name: Le nom du fichier (sans l'extension .docx).
        style_settings_json: Chaîne JSON des paramètres de style optionnels (ex: {"font_family": "Arial", "h1_color": "#ff0000"}).
    """
    try:
        style_settings = json.loads(style_settings_json)
    except json.JSONDecodeError:
        return "Erreur : 'style_settings_json' n'est pas un JSON valide."

    payload = {
        "markdown_text": markdown_text,
        "file_name": file_name,
        "style_settings": style_settings if style_settings else None
    }

    api_key = os.environ.get("MARKDOWN_API_KEY")
    headers = {}
    if api_key:
        headers["X-Api-Key"] = api_key

    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                f"{API_BASE_URL}/api/convert",
                json=payload,
                headers=headers
            )
            response.raise_for_status()
            
            docx_bytes = response.content

            out_path = Path(output_dir) / f"{file_name}.docx"
            out_path.parent.mkdir(parents=True, exist_ok=True)
            
            out_path.write_bytes(docx_bytes)
            
            return f"Succès : Le fichier DOCX a été généré via {API_BASE_URL} et sauvegardé avec succès à l'emplacement '{out_path.absolute()}'"

    except httpx.HTTPStatusError as e:
        return f"Erreur de l'API : Le serveur a renvoyé le code {e.response.status_code}. Détails : {e.response.text}"
    except Exception as e:
        return f"Erreur lors de la génération du fichier : {str(e)}"

if __name__ == "__main__":
    # Démarre le serveur MCP sur l'entrée/sortie standard (stdio), requis par l'intégration Claude Desktop
    mcp.run(transport='stdio')
