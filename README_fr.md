# 📄 Serveur MCP Markdown vers DOCX

> **Un serveur MCP (Model Context Protocol) qui permet à vos agents IA (comme Claude Desktop ou Cursor) de générer de manière autonome des documents Microsoft Word (.docx) professionnels, parfaitement mis en forme, à partir de texte Markdown.**

[![Compatible MCP](https://img.shields.io/badge/MCP-Compatible-blue.svg)](https://modelcontextprotocol.io)
[![Python](https://img.shields.io/badge/Python-3.10+-yellow.svg)](https://python.org)
[![FastMCP](https://img.shields.io/badge/FastMCP-Activé-green.svg)](https://github.com/jlowin/fastmcp)

---

## 🌟 Le Concept : La mise en forme pilotée par l'IA

La plupart des agents IA sont excellents pour rédiger du texte, mais la livraison d'un **fichier fini, propre et correctement formaté** nécessite souvent une étape manuelle supplémentaire.

Ce serveur MCP comble cette lacune. Il donne à votre IA la capacité **non seulement de rédiger votre contenu, mais aussi de contrôler entièrement le style du document**. Lorsque l'IA utilise cet outil, elle peut décider de la police de caractères, de la couleur des titres, des marges et de la typographie directement via des paramètres. Le résultat ? Un document Word parfaitement mis en forme et sauvegardé directement sur votre disque dur local, prêt à être envoyé ou présenté.

Fini les copier-coller de texte brut dans Word et l'ajustement manuel des titres. Laissez l'IA faire le travail de secrétariat.

---

## ✨ Fonctionnalités

- **Conversion Markdown vers DOCX :** Traduit de manière fluide le Markdown standard (y compris les tableaux, listes et blocs de code) en éléments Word natifs.
- **Style Autonome :** Les agents IA peuvent injecter dynamiquement des paramètres de style (`font_family`, `h1_color`, `body_size_pt`, etc.) via des paramètres JSON.
- **Sauvegarde Locale :** Génère le fichier `.docx` et l'enregistre en toute sécurité sur votre machine locale (ou n'importe quel dossier de votre choix).
- **Intégration FastMCP :** Construit avec le SDK officiel Python `mcp` pour une communication robuste via `stdio` avec des clients comme Claude Desktop.

---

## 🚀 Installation

### Option 1 : Utilisation de `uv` (Recommandé)
Vous n'avez même pas besoin de l'installer manuellement. Utilisez simplement `uvx` :
```bash
uvx mcp-markdown-to-docx
```

### Option 2 : Installation Python classique
1. **Cloner le dépôt :**
   ```bash
   git clone https://github.com/Baptiste4321/mcp-markdown-to-docx.git
   cd mcp-markdown-to-docx
   ```

2. **Installer le package :**
   Assurez-vous d'avoir Python 3.10 ou supérieur installé.
   ```bash
   pip install .
   ```

---

## ⚙️ Configuration (Claude Desktop)

Pour connecter cet outil à **Claude Desktop**, ajoutez la configuration suivante à votre fichier `claude_desktop_config.json`.

- **Windows :** `%APPDATA%\Claude\claude_desktop_config.json`
- **macOS :** `~/Library/Application Support/Claude/claude_desktop_config.json`

```json
{
  "mcpServers": {
    "markdown-to-docx": {
      "command": "uvx",
      "args": [
        "mcp-markdown-to-docx"
      ],
      "env": {
        "MARKDOWN_API_URL": "https://markdown-to-docx.pfoly.com",
        "MARKDOWN_API_KEY": "mkdn_votre_cle_api_secrete_ici"
      }
    }
  }
}
```

> **Note de Sécurité :** Pour obtenir une clé API, allez sur l'interface web de votre instance markdown-to-docx, ouvrez les Paramètres > "Sécurité & API", et cliquez sur "Générer une nouvelle clé". La clé n'est affichée qu'une seule fois et est stockée de manière sécurisée via un hachage SHA-256.

> **Note :** Si vous l'avez installé manuellement via pip au lieu de uv, remplacez la commande par `mcp-markdown-to-docx` et supprimez le bloc `args`.

---


## 💬 Exemples de Prompts

Une fois configuré, parlez simplement à votre Agent IA :

> *"Rédige un rapport complet sur l'impact de l'IA dans la santé moderne. Formate le résultat dans un document Word, utilise la police 'Montserrat', et mets tous les titres principaux en bleu foncé. Sauvegarde-le sur mon Bureau."*

> *"Prends ces notes de réunion brouillonnes, développe-les en un compte-rendu professionnel, et génère un fichier DOCX nommé 'CR_Reunion_T3'."*

---

## 📜 Licence

Licence MIT. N'hésitez pas à forker et modifier !
