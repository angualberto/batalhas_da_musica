# generate_assets.py
# Execute este script uma vez com: python generate_assets.py

import base64
import os

print("Iniciando a geração de arquivos de imagem...")

images_data = {
    'hero_idle.png': 'iVBORw0KGgoAAAANSUhEUgAAAEAAAABQCAYAAACp8Z5+AAAAAXNSR0IArs4c6QAAAARnQU1BAACxjwv8YQUAAAAJcEhZcwAADsMAAA7DAcdvqGQAAAIoSURBVHhe7ZxBcsIwEEX/qFV3sC5gL9gdLMyCLWBv2B2s3YEMwA6wB+wOFrA3YJ09SGpCkzYk9SR+k0fSQvJ8/Jt0SCAg5eDBgwf/K1A6rN9e8v5dO5ZeaYd+f1/y/tY3LNVvI8Q/8y7LslQzzY5lWSKkP6gUCLGfKgn0i0470d9BJCBE77c4y/I6ADGZjsyfAZda2bbxESNivkZm2I2dEBGxHzr5EGI+VcbwvoEIMR8qI/g/RGSdlG/tCMiYj5URrB3iMi6KADxZ52M+VARwecYERkXByD+rJMR86EiMs+JyLgoAPFnL8R8qIjMcyLyjfxTAOLPWgjx/+Mi66QAEH/WQsj50Zl2RkTMh4qM+VARmXdExn2oSMi50Zl2RkTMh4qM+VARmXdExn2oSMi50Zl2RkTMh4qM+VARmXdExn2oSMi50Zl2RkTMh4qM+VARmXdExn2oSMi50Zl2RkTMh4qM+VARmXdExn2oSMi50Zl2RkTMh4qM+VARmXdExn2oSMi50Zl2RkTMh4qM+VARmXdExn2oSMi50Zl2RkTMh4qM+VARmXdExn2oSMi50Zl2RkTMh4qM+VARmXdExn2oSMi50Zl2RkTMh4qM+VARmXdExn2oSMi50Zl2RkTMh4qM+VARmXdExn2oSMi50Zl2RkTMh4qM+VARmXdExn2oSMi50Zl2RkTMh4qM+VARmXdExn2oSMi50Zl2RkTMh4qM+VARmXdExn2oSMi50Zl2RkTMh4qM+VARmXdExn2oSMi50Zl2xuhvwBcB4pcB4pcB4pcB4pcB4pcB4pcB4pcB4pdBLr8Z33x1s6oBTwOCBw/+/x88yN9PEaK0x7X/9AAAAABJRU5ErkJggg==',
    'note_correct.png': 'iVBORw0KGgoAAAANSUhEUgAAACAAAAAgCAYAAABzenr0AAAAAXNSR0IArs4c6QAAAARnQU1BAACxjwv8YQUAAAAJcEhZcwAADsMAAA7DAcdvqGQAAADISURBVFhH7daxDYAwEATRfv+d2QkSkZACWADsIFzYAv8qUjY0yZNkp8mCJCxfgB8wLCxMOxgWFgasGhYWBqwaFhYGriAWFgauIBYWBq4gFrZgWA2wGjigs4GVDWgsQGfNsgIY0FmDyQLSButsZwcay58A3QLSrYCEwGgA1AFoTjQGQLsCZo/sNeCVAToLyHwA2hMIPsBVAf0C0hNwUgBaCWhZAMUCLgugWkCrArQCkPagK0DLAlYVoA0hfW/e80+W1/j9+QdTh3oG/wHNCn2NC5HbMAAAAABJRU5ErkJggg==',
    'villain_maestro.png': 'iVBORw0KGgoAAAANSUhEUgAAAFEAAABQCAYAAADt+sBvAAAAAXNSR0IArs4c6QAAAARnQU1BAACxjwv8YQUAAAAJcEhZcwAADsMAAA7DAcdvqGQAAAIQSURBVHhe7ZtNcsQgDEV/Hw5XYx1Ox1kcx5Edx9I4iSNiJDOKbWwPbFUI9I/wA4nEy+fXFxcX/4fADFzFq1y2Y/U6V2zFz5/bd6/f/3pYqvVz4h95N0pLNVq7UVqKRBv9gWJQItGfKgmU9zqdCn8HiRCI/m9xlpYCAJE2R+YfQKea7Wz4iJGIfSMy2A2dEBGxHzp5EGI+VcbwvoEIMR8qI/g/RGSdlG/tCMiYj5URrB3iMi6KADxZ52M+VARwecYERkXByD+rJMR86EiMs+JyLgoAPFnL8R8qIjMcyLyjfxTAOLPWgjx/+Mi66QAEH/WQsj50Zl2RkTMh4qM+VARmXdExn2oSMi50Zl2RkTMh4qM+VARmXdExn2oSMi50Zl2RkTMh4qM+VARmXdExn2oSMi50Zl2RkTMh4qM+VARmXdExn2oSMi50Zl2RkTMh4qM+VARmXdExn2oSMi50Zl2RkTMh4qM+VARmXdExn2oSMi50Zl2RkTMh4qM+VARmXdExn2oSMi50Zl2RkTMh4qM+VARmXdExn2oSMi50Zl2RkTMh4qM+VARmXdExn2oSMi50Zl2RkTMh4qM+VARmXdExn2oSMi50Zl2xuhvwBcB4pcB4pcB4pcB4pcB4pcB4pcB4pcB4pdBLr8Z33x1s6oBTwNxcfFP/gH6FB/iE42w6QAAAABJRU5ErkJggg==',
    'projectile_ray.png': 'iVBORw0KGgoAAAANSUhEUgAAABgAAAAwCAYAAABafR3VAAAAAXNSR0IArs4c6QAAAARnQU1BAACxjwv8YQUAAAAJcEhZcwAADsMAAA7DAcdvqGQAAABoSURBVFhH7c5BCQAwDALBv/9p5wCRhB7soCPJPmxtvQCwAgArALACACsAsAIArQBCCYQQCSGQkSAkEAIhAxISkICEBCQEIQkBgRAQGAkBgZBAiAAISwAWEgALCUALzwfcYQT9AlYwEgAAAABJRU5ErkJggg=='
}


# Novo: salvar nos diretórios corretos do projeto
save_map = {
    'hero_idle.png': 'images/hero/hero_idle.png',
    'note_correct.png': 'images/notes/note_correct.png',
    'villain_maestro.png': 'images/villain/villain_maestro.png',
    'projectile_ray.png': 'images/villain/projectile_ray/projectile_ray.png',
}

for filename, data in images_data.items():
    image_path = save_map.get(filename, f'images/{filename}')
    os.makedirs(os.path.dirname(image_path), exist_ok=True)
    with open(image_path, "wb") as f:
        f.write(base64.b64decode(data))
    print(f"-> Arquivo '{image_path}' salvo com sucesso!")

print("\nProcesso concluído. Todas as imagens foram geradas.")
