# intent-router-hybrid-search

Router d intention et ranking hybride simple pour recherche semantique.

## Demo

```bash
python main.py --query "100 implementation module endpoint" --items '[
  {"id":"a","embed":0.63,"bm25":0.41,"chunk_type":"theory"},
  {"id":"b","embed":0.59,"bm25":0.52,"chunk_type":"implementation"}
]'
```

## Publication GitHub

```powershell
.\publish_to_github.ps1 -Owner ErrorCat04 -Visibility public -Push
```
