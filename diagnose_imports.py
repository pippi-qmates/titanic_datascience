"""
Script di diagnostica per capire perché Python/Pytest non trova il pacchetto 'titanic'.
Salvalo nella root del progetto e lancialo con:
    python diagnose_imports.py
"""

import os
import sys
import importlib.util
import traceback

print("=" * 80)
print("🔍 DIAGNOSTICA IMPORT TITANIC")
print("=" * 80)

# 1️⃣ Mostra directory corrente
cwd = os.getcwd()
print(f"📂 Working directory: {cwd}")

# 2️⃣ Mostra i primi percorsi di sys.path
print("\n🧩 sys.path:")
for i, p in enumerate(sys.path[:10]):
    print(f"  {i:>2}: {p}")

# 3️⃣ Controlla se la cartella 'titanic' esiste
titanic_path = os.path.join(cwd, "titanic")
if os.path.isdir(titanic_path):
    print(f"\n✅ Cartella 'titanic' trovata in: {titanic_path}")
else:
    print(f"\n❌ Cartella 'titanic' NON trovata in {cwd}")

# 4️⃣ Controlla se '__init__.py' esiste
init_path = os.path.join(titanic_path, "__init__.py")
if os.path.isfile(init_path):
    print("✅ File __init__.py presente.")
else:
    print("❌ Manca il file __init__.py in 'titanic'.")

# 5️⃣ Prova a importare titanic
print("\n🧠 Tentativo di import 'titanic'...")
try:
    import titanic
    print(f"✅ Import riuscito! File caricato da: {titanic.__file__}")
except Exception:
    print("❌ Import fallito. Traceback:")
    traceback.print_exc()

# 6️⃣ Prova a importare i moduli interni
print("\n🧪 Tentativo di import 'titanic.data' e 'titanic.models'...")
for module in ["titanic.data", "titanic.models"]:
    try:
        spec = importlib.util.find_spec(module)
        if spec:
            print(f"✅ {module} trovato → {spec.origin}")
        else:
            print(f"❌ {module} non trovato")
    except Exception:
        print(f"💥 Errore durante import di {module}:")
        traceback.print_exc()

print("\n" + "=" * 80)
print("Fine diagnostica 🩺\n")
