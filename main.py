import csv
import matplotlib.pyplot as plt
import plotly.graph_objects as go

# ======================
# 1. LECTURE CSV
# ======================
ventes = []

with open("ventes.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        prix = float(row["Prix"])
        qte = int(row["Quantite"])
        remise = float(row["Remise"])

        ca_brut = prix * qte
        ca_net = ca_brut * (1 - remise / 100)
        tva = ca_net * 0.20

        ventes.append({
            "ID": row["ID"],
            "Prix": prix,
            "Quantite": qte,
            "Remise": remise,
            "CA_Brut": ca_brut,
            "CA_Net": ca_net,
            "TVA": tva
        })

# ======================
# 2. SECURITE
# ======================
if not ventes:
    print("❌ Fichier vide")
    exit()

# ======================
# 3. ANALYSE GLOBALE
# ======================
ca_total = round(sum(v["CA_Net"] for v in ventes), 2)
best = max(ventes, key=lambda x: x["CA_Net"])

print("💰 CA Total :", ca_total)
print("🏆 Meilleur produit ID :", best["ID"])

# ======================
# 4. EXPORT CSV FINAL
# ======================
with open("resultats_final.csv", "w", newline="", encoding="utf-8") as file:
    fieldnames = ["ID", "Prix", "Quantite", "Remise", "CA_Brut", "CA_Net", "TVA"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(ventes)

# ======================
# 5. PREPARATION DATA
# ======================
ids = [v["ID"] for v in ventes]
ca_net = [v["CA_Net"] for v in ventes]
tva = [v["TVA"] for v in ventes]

best_index = max(range(len(ca_net)), key=lambda i: ca_net[i])

colors = ["blue"] * len(ids)
colors[best_index] = "red"

# ======================
# 6. DASHBOARD MATPLOTLIB
# ======================
plt.figure(figsize=(12, 4))

# CA Net
plt.subplot(1, 3, 1)
bars = plt.bar(ids, ca_net, color=colors)
plt.title("CA Net")

for bar in bars:
    y = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, y, round(y, 2),
             ha='center', va='bottom')

# TVA
plt.subplot(1, 3, 2)
plt.bar(ids, tva, color="orange")
plt.title("TVA")

# Evolution
plt.subplot(1, 3, 3)
plt.plot(ids, ca_net, marker='o', label="CA Net")
plt.plot(ids, tva, marker='o', linestyle='--', label="TVA")
plt.title("Evolution")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("dashboard_pro.png")
plt.show()

# ======================
# 7. DASHBOARD WEB (PLOTLY)
# ======================
fig = go.Figure()

fig.add_trace(go.Bar(
    x=ids,
    y=ca_net,
    name="CA Net",
    marker_color=colors
))

fig.add_trace(go.Bar(
    x=ids,
    y=tva,
    name="TVA",
    marker_color="orange"
))

fig.add_trace(go.Scatter(
    x=ids,
    y=ca_net,
    mode="lines+markers",
    name="CA Net (courbe)"
))

fig.add_trace(go.Scatter(
    x=ids,
    y=tva,
    mode="lines+markers",
    name="TVA (courbe)"
))

fig.update_layout(
    title="📊 Dashboard des Ventes",
    xaxis_title="Produits",
    yaxis_title="Valeurs",
    barmode="group"
)

fig.write_html("dashboard.html")
fig.show()
