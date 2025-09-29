# 1. Importação das bibliotecas necessárias
import pandas as pd
import matplotlib.pyplot as plt

# 2. Leitura e exploração inicial dos dados
try:
    df = pd.read_csv('Salary_Data.csv')
except FileNotFoundError:
    print("Erro: O arquivo 'Salary_Data.csv' não foi encontrado no mesmo diretório.")
    exit()

print("--- Amostra dos dados ---")
print(df.head())

print("\n--- Informações do DataFrame ---")
df.info()

# 3. Análise: Média Salarial por Faixa de Experiência
print("\n--- Gerando gráfico de Média Salarial por Faixa de Experiência ---")

if 'Years of Experience' in df.columns and 'Salary' in df.columns:
    df.rename(columns={
        'Years of Experience': 'Anos_de_Experiencia',
        'Salary': 'Salario'
    }, inplace=True)

    # CORREÇÃO AQUI: A lista de labels agora tem 7 itens para as 7 faixas.
    bins = [-1, 3, 6, 10, 13, 17, 20, float('inf')]
    labels = ['0-3 anos', '3-6 anos', '6-10 anos', '10-13 anos', '13-17 anos', '17-20 anos', '20+ anos']

    df['Faixa_de_Experiencia'] = pd.cut(df['Anos_de_Experiencia'], bins=bins, labels=labels, right=True)

    media_salarial_por_faixa = df.groupby('Faixa_de_Experiencia')['Salario'].mean().round(2)

    print("\nMédia Salarial por Faixa de Experiência:")
    print(media_salarial_por_faixa)

    plt.style.use('seaborn-v0_8-whitegrid')
    fig, ax = plt.subplots(figsize=(12, 7))
    media_salarial_por_faixa.plot(kind='bar', ax=ax, color='green')

    ax.set_title('Média Salarial por Faixa de Anos de Experiência', fontsize=16, fontweight='bold')
    ax.set_xlabel('Faixa de Anos de Experiência', fontsize=12)
    ax.set_ylabel('Média Salarial (em $)', fontsize=12)
    ax.tick_params(axis='x', rotation=45)
    plt.tight_layout()

    plt.savefig('media_salarial_por_faixa.png')
    print("\nGráfico 'media_salarial_por_faixa.png' foi gerado e salvo.")
else:
    print(
        "\nAVISO: As colunas 'Years of Experience' e/ou 'Salary' não foram encontradas. A análise por experiência foi pulada.")

# 4. Análise: Média Salarial por Nível de Formação
# CORREÇÃO AQUI: Verificando a coluna 'Education Level' e renomeando
if 'Education Level' in df.columns:
    df.rename(columns={'Education Level': 'Nivel_Escolaridade'}, inplace=True)

    print("\n--- Gerando gráfico de Média Salarial por Nível de Formação ---")

    mapeamento_formacao = {
        "Bachelor's": "Bachelor's Degree",
        "Master's": "Master's Degree",
        "phD": "PhD"
    }
    df['Nivel_Escolaridade'] = df['Nivel_Escolaridade'].replace(mapeamento_formacao)

    media_salarial_por_formacao = df.groupby('Nivel_Escolaridade')['Salario'].mean().sort_values(ascending=False).round(
        2)

    print("\nMédia Salarial por Nível de Formação:")
    print(media_salarial_por_formacao)

    plt.style.use('seaborn-v0_8-whitegrid')
    fig, ax = plt.subplots(figsize=(10, 6))
    media_salarial_por_formacao.plot(kind='bar', ax=ax, color='red')

    ax.set_title('Média Salarial por Nível de Formação', fontsize=16, fontweight='bold')
    ax.set_xlabel('Nível de Formação', fontsize=12)
    ax.set_ylabel('Média Salarial (em $)', fontsize=12)
    ax.tick_params(axis='x', rotation=0)
    plt.tight_layout()

    plt.savefig('media_salarial_por_formacao.png')
    print("\nGráfico 'media_salarial_por_formacao.png' foi gerado e salvo.")
else:
    print("\nAVISO: A coluna 'Education Level' não foi encontrada. A análise por formação foi pulada.")