# 📈 Calculadora de Sinais e Sistemas

Uma poderosa calculadora interativa para análise e operações com sinais contínuos e discretos. Desenvolvida em Python, a ferramenta resolve expressões matemáticas analiticamente, plota gráficos de alta qualidade e extrai propriedades avançadas (como Energia, Potência e Paridade) para estudantes, engenheiros e pesquisadores da área de Processamento de Sinais.

---

## ✨ Funcionalidades

- **🧮 Parsing Matemático:** Suporte para funções trigonométricas, exponenciais e polinomiais (`sen(t)`, `e^(-t)`, `t^2`).
- **📊 Gráficos Interativos:** Plotagem em tempo real usando Plotly, com suporte nativo a múltiplos sinais simultâneos, diferenciação por cores, zoom, pan e grid dinâmico.
- **🔄 Transformações:** Aplique reflexão temporal ($x(t) \rightarrow x(-t)$) e deslocamento ($x(t) \rightarrow x(t - t_0)$) com apenas um clique.
- **➕ Operações entre Sinais:** Some, subtraia, multiplique ou divida múltiplos sinais algébrica e visualmente.
- **📐 Análise de Propriedades:**
  - Verificação analítica de simetria (sinais Pares e Ímpares).
  - Cálculo de **Energia Total** via integração simbólica contínua ou somatório discreto ($\int |x(t)|^2 dt$ ou $\sum |x[n]|^2$).
  - Cálculo de **Potência Média** no limite ao infinito.
- **🖥️ Dual Mode:** Pode ser executada como um app web no navegador (Streamlit) ou empacotada como um software executável de Desktop nativo (.exe).

---

## Tecnologias Utilizadas

- **[Python 3](https://www.python.org/)**: Linguagem principal.
- **[Streamlit](https://streamlit.io/)**: Framework para a construção da interface do usuário de forma ágil e moderna.
- **[SymPy](https://www.sympy.org/)**: Motor de Álgebra Computacional (CAS) responsável pela matemática simbólica, derivadas e integrais exatas.
- **[NumPy](https://numpy.org/)**: Avaliação numérica ultrarrápida dos tensores para plotagem.
- **[Plotly](https://plotly.com/)**: Biblioteca responsável pela geração dos gráficos interativos 2D.
- **[PyWebView](https://pywebview.flowrl.com/) & [PyInstaller](https://pyinstaller.org/)**: Usados para converter a interface web em um software Desktop autônomo.

---

##  Como Executar

### Pré-requisitos
Certifique-se de ter o Python instalado na sua máquina (recomenda-se versão 3.9 ou superior).

### Instalação

1. Clone o repositório:
```bash
git clone https://github.com/SEU_USUARIO/calculadora-sinais.git
cd calculadora-sinais
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

### Modo 1: Executando no Navegador (Web App)
Inicie o servidor Streamlit local com o comando:
```bash
python -m streamlit run app.py
```
O aplicativo abrirá automaticamente no seu navegador padrão em `http://localhost:8501`.

### Modo 2: Executando como Software de Desktop (.exe)
Para Windows, você pode rodar a aplicação em sua própria janela nativa (sem depender de navegador).

- Para apenas **abrir a janela de desktop** sem empacotar, rode:
  ```bash
  python desktop_app.py
  ```
- **Versão Pronta**: Se você apenas deseja baixar o aplicativo pronto e rodar, baixe o arquivo `CalculadoraSinais.zip` diretamente deste repositório, extraia em uma pasta e clique duas vezes no `CalculadoraSinais.exe`.

---

##  Contribuindo
Contribuições são super bem-vindas! Se você tiver sugestões de novas operações (como Convolução, Transformada de Fourier ou Laplace), sinta-se à vontade para:
1. Fazer um Fork do projeto
2. Criar uma branch para sua feature (`git checkout -b feature/NovaTransformada`)
3. Fazer o commit das suas mudanças (`git commit -m 'Add Transformada de Fourier'`)
4. Fazer o push para a branch (`git push origin feature/NovaTransformada`)
5. Abrir um Pull Request

---

##  Licença
Distribuído sob a licença MIT. Veja `LICENSE` para mais informações.
