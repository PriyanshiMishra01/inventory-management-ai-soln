import json
import os

def fix_notebook(notebook_path):
    with open(notebook_path, 'r', encoding='utf-8') as f:
        nb = json.load(f)
    
    modified = False
    for cell in nb['cells']:
        if cell['cell_type'] == 'code':
            source = ''.join(cell['source'])
            if 'from kerastuner import' in source:
                # Replace the import
                new_source = source.replace('from kerastuner import', 'from keras_tuner import')
                cell['source'] = new_source.split('\n')
                # Add newlines back
                cell['source'] = [line + '\n' if i < len(cell['source'])-1 else line 
                                 for i, line in enumerate(cell['source'])]
                modified = True
                break
    
    if modified:
        with open(notebook_path, 'w', encoding='utf-8') as f:
            json.dump(nb, f, indent=1)
        print(f"Fixed {notebook_path}")
    else:
        print(f"No changes needed for {notebook_path}")

# Fix all LSTM notebooks
lstm_dir = r'LSTM_model'
for notebook in ['LSTM_SEASON_PN2.ipynb', 'LSTM_SEASON_QTY2.ipynb']:
    notebook_path = os.path.join(lstm_dir, notebook)
    if os.path.exists(notebook_path):
        fix_notebook(notebook_path)
