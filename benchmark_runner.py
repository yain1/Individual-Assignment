import subprocess
import csv
import locale

# Forzamos el uso de punto decimal independientemente del idioma del sistema
locale.setlocale(locale.LC_NUMERIC, "C")

programs = {
    "C": ["./matrix.exe"],
    "Python": ["python", "matrix.py"],
    "Java": ["java", "Matrix"]
}

sizes = [10, 100, 300, 500, 700, 1000]

results = []  # almacenaremos aquí los resultados antes de escribir el CSV

for n in sizes:
    print(f"\n==== Matrix size {n} ====")
    for lang, cmd in programs.items():
        run_cmd = cmd + [str(n)]
        print(f"Running {lang} with n={n} ...")
        result = subprocess.run(run_cmd, capture_output=True, text=True)
        output = result.stdout.strip()
        print(output)

        try:
            # Normalizamos separadores decimales (coma -> punto)
            output = output.replace(",", ".")
            time_part = output.split("Time=")[1]
            time_value = float(time_part)
            results.append([lang, n, time_value])
        except Exception:
            print(f"⚠️ No se pudo parsear el resultado de {lang} (n={n})")

# Ahora escribimos el CSV de una vez (cerrando bien el archivo)
with open("results.csv", "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Language", "MatrixSize", "TimeSeconds"])
    writer.writerows(results)

print("\n✅ Benchmark terminado. Resultados guardados en 'results.csv'")
