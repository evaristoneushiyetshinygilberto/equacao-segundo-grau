# equacao-segundo-grau
import math

print("🧮 Calculadora de Equação do Segundo Grau")

try:
    a = float(input("Digite o valor de a: "))
    b = float(input("Digite o valor de b: "))
    c = float(input("Digite o valor de c: "))

    if a == 0:
        print("⚠️ Isso não é uma equação do segundo grau, pois o valor de 'a' não pode ser zero.")
    else:
        delta = b**2 - 4*a*c
        print(f"\n🔍 Valor de Δ (delta): {delta:.2f}")

        if delta < 0:
            print("❌ Não existem soluções reais.")
        elif delta == 0:
            x = -b / (2*a)
            print(f"✅ Existe uma solução real: x = {x:.2f}")
        else:
            x1 = (-b + math.sqrt(delta)) / (2*a)
            x2 = (-b - math.sqrt(delta)) / (2*a)
            print("✅ Existem duas soluções reais:")
            print(f"x₁ = {x1:.2f}")
            print(f"x₂ = {x2:.2f}")

except ValueError:
    print("❌ Entrada inválida. Certifique-se de digitar números válidos.")
