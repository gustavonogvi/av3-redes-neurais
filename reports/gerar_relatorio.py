from fpdf import FPDF, XPos, YPos
from pathlib import Path

FIGS = Path(__file__).parent / "figures"
OUT  = Path(__file__).parent / "relatorio_av3.pdf"

TITLE   = "Classificacao de Fontes Tipograficas com Redes Neurais Convolucionais"
AUTHORS = "Gustavo Vinhas Nogueira (2310366)  -  Wadson Gurgel Satiro (1320529)"
COURSE  = "T326 - Ciencia de Dados  |  Prof. Rilder de Sousa Pires  |  UNIFOR"
DATE    = "Junho de 2026"

SIDE_BY_SIDE_H = 58


class PDF(FPDF):
    def header(self):
        if self.page_no() == 1:
            return
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(140, 140, 140)
        self.cell(
            0, 7,
            "Classificacao de Fontes Tipograficas - T326 UNIFOR",
            align="R",
            new_x=XPos.LMARGIN,
            new_y=YPos.NEXT,
        )
        self.ln(1)
        self.set_draw_color(200, 200, 200)
        self.line(self.l_margin, self.get_y(), self.w - self.r_margin, self.get_y())
        self.ln(4)
        self.set_text_color(0, 0, 0)

    def footer(self):
        self.set_y(-14)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(140, 140, 140)
        self.cell(0, 8, f"Pagina {self.page_no()}", align="C")
        self.set_text_color(0, 0, 0)

    def section(self, num: str, title: str) -> None:
        self.ln(2)
        self.set_font("Helvetica", "B", 12)
        self.set_fill_color(240, 240, 240)
        self.cell(
            0, 9, f"{num}. {title}",
            fill=True,
            new_x=XPos.LMARGIN,
            new_y=YPos.NEXT,
        )
        self.ln(3)

    def subsection(self, title: str) -> None:
        self.set_font("Helvetica", "B", 10)
        self.cell(0, 7, title, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(1)

    def body(self, text: str) -> None:
        self.set_font("Helvetica", "", 10)
        self.multi_cell(0, 6, text)
        self.ln(2)

    def figure(self, path: Path, caption: str, x: float, w: float) -> None:
        if not path.exists():
            return
        self.image(str(path), x=x, w=w)
        self.set_font("Helvetica", "I", 9)
        self.set_text_color(80, 80, 80)
        self.multi_cell(0, 6, caption, align="C")
        self.set_text_color(0, 0, 0)
        self.ln(4)

    def figures_side_by_side(
        self,
        left: Path,
        right: Path,
        caption: str,
        w: float = 82,
        gap: float = 4,
    ) -> None:
        left_ok  = left.exists()
        right_ok = right.exists()
        if not left_ok and not right_ok:
            return
        y0 = self.get_y()
        if left_ok:
            self.image(str(left),  x=self.l_margin,          y=y0, w=w)
        if right_ok:
            self.image(str(right), x=self.l_margin + w + gap, y=y0, w=w)
        self.ln(SIDE_BY_SIDE_H)
        self.set_font("Helvetica", "I", 9)
        self.set_text_color(80, 80, 80)
        self.multi_cell(0, 6, caption, align="C")
        self.set_text_color(0, 0, 0)
        self.ln(4)

    def table_header(self, cols: list[str], widths: list[float]) -> None:
        self.set_font("Helvetica", "B", 9)
        self.set_fill_color(220, 220, 220)
        for text, w in zip(cols, widths):
            self.cell(w, 7, text, border=1, fill=True)
        self.ln()

    def table_row(self, cols: list[str], widths: list[float]) -> None:
        self.set_font("Helvetica", "", 9)
        for text, w in zip(cols, widths):
            self.cell(w, 7, text, border=1)
        self.ln()


pdf = PDF()
pdf.set_auto_page_break(auto=True, margin=22)
pdf.set_margins(25, 18, 25)

pdf.add_page()
pdf.ln(35)
pdf.set_font("Helvetica", "B", 17)
pdf.set_text_color(20, 20, 20)
pdf.multi_cell(
    0, 11,
    "Classificacao de Fontes Tipograficas com\nRedes Neurais Convolucionais",
    align="C",
)
pdf.ln(10)
pdf.set_font("Helvetica", "", 11)
pdf.multi_cell(0, 7, AUTHORS, align="C")
pdf.ln(3)
pdf.set_font("Helvetica", "", 10)
pdf.set_text_color(80, 80, 80)
pdf.multi_cell(0, 6, COURSE, align="C")
pdf.ln(2)
pdf.multi_cell(0, 6, DATE, align="C")
pdf.set_text_color(0, 0, 0)
pdf.ln(18)
pdf.set_fill_color(245, 245, 245)
pdf.set_draw_color(180, 180, 180)
pdf.set_font("Helvetica", "B", 10)
pdf.cell(0, 8, "Resumo", fill=True, border=1, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.set_font("Helvetica", "", 10)
pdf.multi_cell(
    0, 6,
    "Este trabalho aplica redes neurais convolucionais ao problema de classificacao "
    "automatica de fontes tipograficas em imagens de texto. Dois modelos foram treinados "
    "e comparados: uma CNN construida do zero e uma ResNet18 com transfer learning, "
    "utilizando o dataset 20 Fonts Classification (Kaggle), com 20.000 imagens de 20 "
    "fontes distintas. A CNN obteve 99,57% de acuracia no conjunto de teste; a ResNet18 "
    "atingiu 99,93%, cometendo apenas 2 erros em 3.000 amostras. Os resultados mostram "
    "que transfer learning oferece vantagens mesmo em tarefas com dados abundantes.",
    border=1,
)
pdf.set_draw_color(0, 0, 0)

pdf.add_page()
pdf.section("1", "Introducao")
pdf.body(
    "A identificacao automatica de fontes tipograficas em imagens de texto tem aplicacoes "
    "em sistemas de OCR, digitalizacao de documentos, design grafico e analise forense. "
    "O problema consiste em, dada uma imagem com um trecho de texto, determinar qual fonte "
    "tipografica foi utilizada.\n\n"
    "Redes neurais convolucionais (CNNs) sao a abordagem padrao para classificacao de "
    "imagens desde Krizhevsky et al. (2012). Tecnicas de transfer learning permitem "
    "aproveitar modelos pre-treinados em grandes bases de dados, como o ImageNet, "
    "adaptando-os a tarefas especificas com custo computacional reduzido.\n\n"
    "O objetivo deste trabalho e construir um pipeline completo de classificacao de fontes: "
    "analise exploratoria, pre-processamento, treinamento e avaliacao de dois modelos. "
    "O modelo 1 e uma CNN simples, desenvolvida do zero como baseline. O modelo 2 e uma "
    "ResNet18 com pesos pre-treinados no ImageNet, ajustada para o problema."
)
pdf.section("2", "Dataset")
pdf.body(
    "O dataset utilizado foi o 20 Fonts Classification, disponivel publicamente no Kaggle "
    "(samoilovmikhail/20-fonts-classification). Ele contem imagens de amostras de texto "
    "renderizadas em 20 fontes tipograficas distintas.\n\n"
    "Caracteristicas principais:\n"
    "  - Total de imagens: 20.000\n"
    "  - Classes: 20 fontes (Arial, Bookman, Calibri, Candara, CenturyGothic, ComicSansMS,\n"
    "    CourierNew, FranclinGothic, Garamond, Georgia, Helvetica, Lobster, LucidaSans,\n"
    "    MS_Sans_Serif, MonotypeCorsiva, Palatino, SegoeUI, TimesNewRoman,\n"
    "    TrebuchetMS, Verdana)\n"
    "  - Imagens por classe: 1.000 (perfeitamente balanceado)\n"
    "  - Resolucao: 200 x 50 pixels, formato PNG, modo RGB\n"
    "  - Estrutura: pasta plana (data/files/) + arquivo metadata.csv\n\n"
    "O arquivo metadata.csv tem tres colunas: FileName, Font e Text."
)
pdf.ln(1)
pdf.figure(
    FIGS / "distribuicao_classes.png",
    "Figura 1 - Distribuicao das classes. Cada fonte tem exatamente 1.000 imagens.",
    x=30, w=150,
)

pdf.add_page()
pdf.section("3", "Analise e Pre-processamento")
pdf.body(
    "A analise exploratoria confirmou o balanceamento perfeito: 1.000 imagens por classe "
    "(Figura 1). Todas as imagens tem resolucao 200 x 50 px e modo RGB, sem variacao de "
    "tamanho ou formato. A Figura 2 mostra amostras visuais de cada classe.\n\n"
    "O brilho medio varia entre as fontes em funcao da espessura dos tracos, mas nao "
    "indica problemas de qualidade. Nao foi identificado nenhum dado corrompido ou "
    "faltante no conjunto."
)
pdf.subsection("Pre-processamento aplicado")
pdf.body(
    "Transformacoes aplicadas em todos os conjuntos:\n"
    "  - Redimensionamento para 224 x 224 px (requisito das arquiteturas pre-treinadas)\n"
    "  - Conversao para tensor PyTorch (valores normalizados para [0, 1])\n"
    "  - Normalizacao com media e desvio padrao do ImageNet\n"
    "    (media = [0,485; 0,456; 0,406], desvio = [0,229; 0,224; 0,225])\n"
    "Adicional no conjunto de treino:\n"
    "  - RandomHorizontalFlip com probabilidade 0,5\n\n"
    "Divisao estratificada por classe:\n"
    "  - Treino: 70% = 14.000 imagens (700 por classe)\n"
    "  - Validacao: 15% = 3.000 imagens (150 por classe)\n"
    "  - Teste: 15% = 3.000 imagens (150 por classe)\n\n"
    "A divisao estratificada garante a proporcao igual entre classes em todas as "
    "particoes, evitando vieses na avaliacao. O carregamento das imagens foi "
    "implementado com uma classe Dataset customizada do PyTorch (FontDataset), "
    "que le cada arquivo PNG sob demanda e aplica as transformacoes configuradas."
)
pdf.figure(
    FIGS / "amostras_por_classe.png",
    "Figura 2 - Tres amostras por classe. E possivel perceber as diferencas visuais entre as fontes.",
    x=15, w=180,
)

pdf.add_page()
pdf.section("4", "Modelagem")
pdf.subsection("4.1  CNN Simples (baseline)")
pdf.body(
    "A CNN foi construida do zero com tres blocos convolucionais:\n"
    "  - Bloco 1: Conv2d(3->32, 3x3) + ReLU + MaxPool2d(2)\n"
    "  - Bloco 2: Conv2d(32->64, 3x3) + ReLU + MaxPool2d(2)\n"
    "  - Bloco 3: Conv2d(64->128, 3x3) + ReLU + MaxPool2d(2)\n"
    "  - AdaptiveAvgPool2d(4, 4)\n"
    "  - Flatten -> Linear(2048, 256) -> ReLU -> Dropout(0,5)\n"
    "  - Linear(256, 20)\n\n"
    "Treinamento: Adam (lr = 1e-3), CrossEntropyLoss, ReduceLROnPlateau "
    "(patience=3, factor=0,5), 20 epocas. O melhor modelo pela perda de validacao "
    "foi salvo como models/cnn_best.pt."
)
pdf.subsection("4.2  ResNet18 com Transfer Learning")
pdf.body(
    "A ResNet18 e uma rede residual com 18 camadas, pre-treinada no ImageNet "
    "(1,2 milhao de imagens, 1.000 classes). Para adapta-la ao problema, a ultima "
    "camada fully connected foi substituida por Linear(512, 20).\n\n"
    "Todo o modelo foi ajustado (fine-tuning completo): como o dataset tem 14.000 "
    "imagens de treino, e suficiente para atualizar todos os pesos sem sobreajuste "
    "severo. A taxa de aprendizado menor (1e-4) preserva os pesos pre-treinados "
    "e evita que o modelo 'esqueca' as representacoes aprendidas no ImageNet.\n\n"
    "Treinamento: Adam (lr = 1e-4), CrossEntropyLoss, ReduceLROnPlateau "
    "(patience=3, factor=0,5), 10 epocas. Modelo salvo como models/resnet18_best.pt."
)
pdf.subsection("4.3  Implementacao")
pdf.body(
    "Linguagem: Python 3.11. Framework: PyTorch 2.6.0 com CUDA 12.4.\n"
    "Hardware: GPU NVIDIA RTX 3050 6GB (laptop). Tempo total de treinamento: "
    "aproximadamente 14 minutos para os dois modelos.\n"
    "Reproducibilidade: seed fixada em 42 para numpy, Python e PyTorch. "
    "Versoes registradas em requirements.txt."
)

pdf.add_page()
pdf.section("5", "Resultados")
pdf.body(
    "Ambos os modelos foram avaliados no conjunto de teste (3.000 imagens, 150 por classe)."
)
widths = [95, 35, 35]
pdf.table_header(["Modelo", "Acuracia", "F1-macro"], widths)
pdf.table_row(["CNN simples (do zero)", "99,57%", "0,9957"], widths)
pdf.table_row(["ResNet18 (transfer learning)", "99,93%", "0,9993"], widths)
pdf.ln(3)
pdf.set_font("Helvetica", "I", 9)
pdf.set_text_color(80, 80, 80)
pdf.multi_cell(0, 6, "Tabela 1 - Comparacao de desempenho no conjunto de teste.", align="C")
pdf.set_text_color(0, 0, 0)
pdf.ln(4)
pdf.body(
    "A CNN simples atingiu 99,57% de acuracia em 20 epocas, resultado expressivo para "
    "um modelo treinado do zero. As classes com menor desempenho foram TimesNewRoman "
    "(F1 = 0,980) e Arial (F1 = 0,990), refletindo a proximidade visual entre fontes "
    "serifadas e sans-serif de design semelhante.\n\n"
    "A ResNet18 obteve 99,93%, cometendo apenas 2 erros nos 3.000 exemplos de teste. "
    "Os dois erros foram da fonte Helvetica: uma vez confundida com TrebuchetMS e uma "
    "vez com Verdana. Essas tres fontes sans-serif compartilham proporcoes e espacamento "
    "muito similares, o que torna a distincao dificil mesmo para humanos.\n\n"
    "As Figuras 3 e 4 mostram as curvas de treinamento. A CNN apresenta convergencia "
    "gradual ao longo das 20 epocas. A ResNet18 ja inicia com acuracia acima de 99% "
    "desde as primeiras epocas, evidenciando o beneficio dos pesos pre-treinados."
)
pdf.figures_side_by_side(
    FIGS / "cnn_curvas.png",
    FIGS / "resnet18_curvas.png",
    "Figura 3 (esq.) - Curvas da CNN simples.  Figura 4 (dir.) - Curvas da ResNet18.",
)
pdf.body(
    "A Figura 5 apresenta a matriz de confusao da ResNet18. A diagonal quase perfeita "
    "confirma que o modelo diferencia corretamente as 20 fontes na quase totalidade dos "
    "casos. A unica celula fora da diagonal com valor nao nulo corresponde a Helvetica "
    "confundida com fontes sans-serif proximas."
)
pdf.figure(
    FIGS / "resnet18_confusion.png",
    "Figura 5 - Matriz de confusao da ResNet18. Diagonal quase perfeita: apenas 2 erros.",
    x=22, w=165,
)

pdf.add_page()
pdf.section("6", "Conclusao")
pdf.body(
    "O trabalho mostrou que redes neurais convolucionais sao altamente eficazes para "
    "classificacao de fontes tipograficas. A CNN desenvolvida do zero atingiu 99,57% "
    "de acuracia, e a ResNet18 com transfer learning chegou a 99,93%, cometendo apenas "
    "2 erros em 3.000 amostras.\n\n"
    "A abordagem de transfer learning se mostrou vantajosa em dois aspectos: acuracia "
    "ligeiramente superior e convergencia mais rapida (10 epocas contra 20 da CNN "
    "simples), com menos oscilacao durante o treinamento. Os pesos pre-treinados no "
    "ImageNet fornecem uma inicializacao muito mais informativa do que pesos aleatorios, "
    "mesmo quando o dominio do problema (fontes tipograficas) e diferente do dominio "
    "de pre-treinamento.\n\n"
    "Limitacoes identificadas:\n"
    "  - O dataset e sintetico: imagens geradas computacionalmente com fundo branco "
    "    uniforme e texto preto, sem variacao de cor, iluminacao ou perspectiva. Em "
    "    documentos reais (digitalizados ou fotografados), o desempenho seria menor.\n"
    "  - Fontes sans-serif visualmente proximas (Helvetica, Verdana, TrebuchetMS) ainda "
    "    geram alguma confusao, o que e esperado dada a semelhanca entre elas.\n\n"
    "Possiveis melhorias para trabalhos futuros:\n"
    "  - Data augmentation mais agressivo: adicao de ruido, variacao de escala, fundos "
    "    texturizados, simulando condicoes reais de digitalizacao\n"
    "  - Testes com arquiteturas mais recentes (EfficientNet, Vision Transformer)\n"
    "  - Avaliacao em amostras reais para medir a diferenca de desempenho entre dados "
    "    sinteticos e naturais\n"
    "  - Uso de imagens com resolucao maior ou recortes com mais caracteres"
)

pdf.add_page()
pdf.section("7", "Referencias e Bibliografia")
pdf.body(
    "HE, K.; ZHANG, X.; REN, S.; SUN, J. Deep Residual Learning for Image Recognition. "
    "In: IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2016.\n\n"
    "KRIZHEVSKY, A.; SUTSKEVER, I.; HINTON, G. ImageNet Classification with Deep "
    "Convolutional Neural Networks. Advances in Neural Information Processing Systems, "
    "v. 25, 2012.\n\n"
    "SAMOILOV, M. 20 Fonts Classification Dataset. Kaggle, 2023. Disponivel em: "
    "https://www.kaggle.com/datasets/samoilovmikhail/20-fonts-classification\n\n"
    "PASZKE, A. et al. PyTorch: An Imperative Style, High-Performance Deep Learning "
    "Library. Advances in Neural Information Processing Systems, v. 32, 2019.\n\n"
    "GOODFELLOW, I.; BENGIO, Y.; COURVILLE, A. Deep Learning. MIT Press, 2016. "
    "Disponivel em: https://www.deeplearningbook.org\n\n"
    "CHOLLET, F. Deep Learning with Python. 2. ed. Manning Publications, 2021."
)

pdf.output(str(OUT))
print(f"Relatorio gerado: {OUT}  ({pdf.page} paginas)")
