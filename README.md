<h1 align="center">📇 Sistema de Cadastro em Terminal</h1>

<p align="center">
  Aplicação em Python para cadastro de pessoas via terminal, com filtros, estatísticas e exportação dos dados para
  <strong>Excel (XLSX)</strong> e <strong>JSON</strong>.
</p>

<p align="center">
  <em>Projeto didático focado em lógica de programação, organização de código e manipulação de listas/dicionários.</em>
</p>

<hr>

<h2>📌 Sumário</h2>
<ul>
  <li><a href="#sobre-o-projeto">Sobre o projeto</a></li>
  <li><a href="#tecnologias">Tecnologias utilizadas</a></li>
  <li><a href="#estrutura-do-projeto">Estrutura de pastas</a></li>
  <li><a href="#instalacao">Instalação e execução</a></li>
  <li><a href="#fluxo-de-uso">Fluxo de uso</a></li>
  <li><a href="#arquivos-do-projeto">Detalhamento dos arquivos</a></li>
  <li><a href="#exportacao">Exportação de dados</a></li>
  <li><a href="#melhorias">Possíveis melhorias</a></li>
  <li><a href="#licenca">Licença</a></li>
</ul>

<hr>

<h2 id="sobre-o-projeto">📖 Sobre o projeto</h2>
<p>
  Este projeto é um sistema simples de <strong>cadastro de pessoas em linha de comando</strong>.  
  Ele permite registrar nome, sobrenome, data de nascimento e sexo, e a partir disso:
</p>

<ul>
  <li>Listar todas as pessoas cadastradas;</li>
  <li>Filtrar por maiores de 18 anos;</li>
  <li>Listar apenas homens ou apenas mulheres;</li>
  <li>Exibir estatísticas gerais (média de idade, total de homens/mulheres, mais novo e mais velho);</li>
  <li>Pesquisar uma pessoa pelo nome completo e editar ou excluir seu cadastro;</li>
  <li>Exportar todos os cadastros para <code>.xlsx</code> ou <code>.json</code>.</li>
</ul>

<p>
  Todos os dados ficam armazenados em memória (em listas e dicionários), o que torna o projeto ótimo para estudo de:
</p>

<ul>
  <li>Estruturas de dados básicas em Python;</li>
  <li>Organização de código em múltiplos módulos;</li>
  <li>Interação com o usuário via terminal;</li>
  <li>Exportação de dados para arquivos externos.</li>
</ul>

<hr>

<h2 id="tecnologias">🛠 Tecnologias utilizadas</h2>
<ul>
  <li><strong>Python 3.x</strong></li>
  <li><strong>openpyxl</strong> – para gerar planilhas Excel (<code>.xlsx</code>);</li>
  <li><strong>json</strong> – para exportar dados em formato JSON;</li>
  <li><strong>datetime</strong> – para cálculo de idade a partir da data de nascimento;</li>
  <li><strong>os.path</strong> – para construir o caminho até a pasta <code>Documents</code> do usuário.</li>
</ul>

<p>
  O arquivo <code>requirements.txt</code> também inclui dependências adicionais como
  <strong>PyInstaller</strong> (empacotamento em executáveis) e bibliotecas relacionadas a automação de interface
  (<strong>PyAutoGUI</strong>, <strong>keyboard</strong>, etc.), que podem ser utilizadas em etapas futuras do projeto.
</p>

<hr>

<h2 id="estrutura-do-projeto">📁 Estrutura do projeto</h2>

<pre><code>.
├── app.py              # Ponto de entrada da aplicação
├── menu.py             # Menus principais, filtros, exportações e edição de cadastros
├── cadastro.py         # Fluxo de cadastro de novas pessoas
├── consultas.py        # Funções de consulta e estatísticas
├── dados.py            # "Banco de dados" em memória (listas e dicionário base)
├── utils.py            # Funções utilitárias (limpar tela, idade, exportar, sair)
└── requirements.txt    # Lista de dependências do projeto
</code></pre>

<hr>

<h2 id="instalacao">🚀 Instalação e execução</h2>

<h3>1. Clonar o repositório</h3>
<pre><code>git clone &lt;URL_DO_REPOSITORIO&gt;
cd &lt;NOME_DA_PASTA&gt;
</code></pre>

<h3>2. (Opcional) Criar um ambiente virtual</h3>
<pre><code>python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
</code></pre>

<h3>3. Instalar dependências</h3>
<pre><code>pip install -r requirements.txt</code></pre>

<h3>4. Executar a aplicação</h3>
<pre><code>python app.py</code></pre>

<p>
  💡 O comando de limpeza de tela está configurado com <code>cls</code>, ideal para <strong>Windows</strong>.  
  Em outros sistemas (Linux/macOS), você pode adaptar a função <code>limpar()</code> em <code>utils.py</code> para usar
  <code>clear</code>, se desejar.
</p>

<hr>

<h2 id="fluxo-de-uso">🔄 Fluxo de uso</h2>

<ol>
  <li>Ao rodar <code>app.py</code>, a tela é limpa e o usuário é direcionado primeiro para o <strong>cadastro</strong> inicial;</li>
  <li>O usuário informa nome, sobrenome, data de nascimento e sexo de uma ou mais pessoas;</li>
  <li>Após encerrar os cadastros iniciais, o programa exibe o <strong>menu principal</strong>;</li>
  <li>No menu principal é possível:
    <ul>
      <li>Acessar filtros de listagem (todas as pessoas, maiores de 18, homens, mulheres);</li>
      <li>Pesquisar alguém pelo nome completo para editar ou excluir o cadastro;</li>
      <li>Ver estatísticas gerais sobre os cadastros;</li>
      <li>Adicionar novos cadastros a qualquer momento;</li>
      <li>Exportar todos os cadastros para XLSX ou JSON;</li>
      <li>Sair do sistema.</li>
    </ul>
  </li>
</ol>

<hr>

<h2 id="arquivos-do-projeto">📂 Detalhamento dos arquivos</h2>

<h3><code>app.py</code> – Ponto de entrada</h3>
<p>
  Este é o arquivo principal que deve ser executado para iniciar o sistema.
</p>
<ul>
  <li>Importa a função <code>cadastro()</code> do módulo <code>cadastro.py</code>;</li>
  <li>Importa a função <code>menu_principal()</code> do módulo <code>menu.py</code>;</li>
  <li>Importa a função <code>limpar()</code> de <code>utils.py</code>;</li>
  <li>Ao iniciar:
    <ol>
      <li>Limpa a tela;</li>
      <li>Abre o fluxo de cadastro para registrar uma ou mais pessoas;</li>
      <li>Em seguida encaminha o usuário para o menu principal.</li>
    </ol>
  </li>
</ul>

<hr>

<h3><code>utils.py</code> – Funções utilitárias</h3>
<p>
  Centraliza funções de apoio reutilizáveis em todo o projeto.
</p>
<ul>
  <li><strong><code>limpar()</code></strong>  
    Limpa a tela do terminal usando o comando <code>cls</code> (Windows).</li>

  <li><strong><code>idade(data_nascimento)</code></strong>  
    Recebe um objeto <code>date</code> e calcula a idade em anos completos, considerando o dia e o mês atuais
    para saber se o aniversário já ocorreu no ano.</li>

  <li><strong><code>exportar_xlsx(lista, nome_arquivo="cadastros.xlsx")</code></strong>
    <ul>
      <li>Confirma com o usuário se deseja realmente exportar;</li>
      <li>Cria um arquivo <code>.xlsx</code> na pasta <code>Documents</code> do usuário;</li>
      <li>Gera uma planilha chamada <strong>"Cadastros"</strong>;</li>
      <li>Usa as chaves dos dicionários da lista para formar o cabeçalho das colunas;</li>
      <li>Adiciona cada dicionário como uma linha na planilha;</li>
      <li>Avisa o usuário sobre o sucesso da operação.</li>
    </ul>
  </li>

  <li><strong><code>exportar_JSON(lista, nome_arquivo="cadastros.json")</code></strong>
    <ul>
      <li>Confirma com o usuário antes de exportar;</li>
      <li>Salva a lista de cadastros em um arquivo JSON identado na pasta <code>Documents</code>;</li>
      <li>Preserva acentos e caracteres especiais (<code>ensure_ascii=False</code>).</li>
    </ul>
  </li>

  <li><strong><code>sair()</code></strong>  
    Limpa a tela e exibe um grande texto em ASCII Art com a palavra "SAIR".  
    (Se desejar encerrar o programa logo em seguida, você pode complementar com <code>sys.exit()</code>.)</li>
</ul>

<hr>

<h3><code>dados.py</code> – Estruturas de dados em memória</h3>
<p>
  Funciona como um pequeno "banco de dados" em memória, definindo as listas e o dicionário utilizados pelos demais módulos.
</p>
<ul>
  <li><code>lista_dicionarios</code> – lista principal com todos os cadastros (cada pessoa é um dicionário);</li>
  <li><code>dados</code> – dicionário temporário usado durante o cadastro de uma pessoa;</li>
  <li><code>lista_mulheres</code> – lista auxiliar para filtragens de mulheres;</li>
  <li><code>lista_homens</code> – lista auxiliar para filtragens de homens;</li>
  <li><code>lista_maiores_18</code> – lista auxiliar para pessoas com mais de 18 anos;</li>
  <li><code>lista_pesquisa</code> – armazena temporariamente o resultado da pesquisa por nome;</li>
  <li><code>lista_idades</code> – armazena as idades para cálculo de média, mais novo e mais velho.</li>
</ul>

<hr>

<h3><code>cadastro.py</code> – Cadastro de novas pessoas</h3>
<p>
  Responsável pelo fluxo de cadastro de pessoas. Trabalha diretamente com o dicionário <code>dados</code> e com a
  lista <code>lista_dicionarios</code>.
</p>

<ul>
  <li>Exibe um cabeçalho em ASCII Art para o módulo de cadastro;</li>
  <li>Solicita:
    <ul>
      <li><strong>Nome</strong> (capitalize usando <code>.title()</code>);</li>
      <li><strong>Sobrenome</strong>;</li>
      <li><strong>Data de nascimento</strong> no formato <code>dd/mm/aaaa</code> (com validação);</li>
      <li><strong>Sexo</strong>: <code>M</code> ou <code>F</code>, armazenando como "Masculino" ou "Feminino".</li>
    </ul>
  </li>
  <li>Calcula a idade usando a função <code>idade()</code> de <code>utils.py</code>;</li>
  <li>Adiciona uma cópia do dicionário <code>dados</code> a <code>lista_dicionarios</code>;</li>
  <li>Permite que o usuário continue cadastrando (<code>S</code>) ou encerre o cadastro (<code>N</code>).</li>
</ul>

<hr>

<h3><code>consultas.py</code> – Filtros e estatísticas</h3>
<p>
  Contém funções que fazem consultas e exibições específicas sobre os cadastros já registrados.
</p>

<ul>
  <li><strong><code>nome_pessoas()</code></strong>  
    Lista o nome completo (nome + sobrenome) de todas as pessoas cadastradas.</li>

  <li><strong><code>maiores_18()</code></strong>  
    Filtra <code>lista_dicionarios</code> e exibe apenas pessoas com <code>Idade &gt; 18</code>, 
    usando a lista auxiliar <code>lista_maiores_18</code> (que é limpa no final).</li>

  <li><strong><code>homens()</code></strong>  
    Filtra e mostra apenas cadastros com <code>Sexo == "Masculino"</code>, usando a lista auxiliar <code>lista_homens</code>.</li>

  <li><strong><code>mulheres()</code></strong>  
    Filtra e mostra apenas cadastros com <code>Sexo == "Feminino"</code>, usando a lista auxiliar <code>lista_mulheres</code>.</li>

  <li><strong><code>pesquisar_nome()</code></strong>  
    Solicita o <strong>nome completo</strong> (nome + sobrenome) e busca em <code>lista_dicionarios</code> pela correspondência exata.  
    Os resultados são armazenados em <code>lista_pesquisa</code>, que depois é utilizada pelas funções de edição e exclusão de cadastro.</li>

  <li><strong><code>estatiscas_gerais()</code></strong>  
    Calcula e exibe:
    <ul>
      <li>Quantidade total de pessoas cadastradas;</li>
      <li>Média de idade;</li>
      <li>Total de mulheres;</li>
      <li>Total de homens;</li>
      <li>Pessoa mais nova (nome completo, idade e sexo);</li>
      <li>Pessoa mais velha (nome completo, idade e sexo).</li>
    </ul>
    Utiliza as listas auxiliares <code>lista_idades</code>, <code>lista_mulheres</code> e <code>lista_homens</code>.
  </li>
</ul>

<hr>

<h3><code>menu.py</code> – Menus e navegação</h3>
<p>
  Centraliza toda a navegação do sistema, apresentando menus, capturando opções do usuário e chamando as funções adequadas.
</p>

<h4>Funções principais</h4>

<ul>
  <li><strong><code>menu_principal()</code></strong>  
    Exibe o menu com as opções:
    <ol>
      <li><strong>Menu de filtros</strong> – chama <code>menu_filtros()</code>;</li>
      <li><strong>Edição de cadastro</strong> – pede uma pesquisa por nome e, se encontrar, chama <code>menu_cadastro()</code>;</li>
      <li><strong>Exibir estatísticas gerais</strong> – chama <code>estatiscas_gerais()</code> de <code>consultas.py</code>;</li>
      <li><strong>Novo cadastro</strong> – chama <code>cadastro()</code> para adicionar mais pessoas;</li>
      <li><strong>Opções de exportações</strong> – chama <code>menu_exportacoes()</code>;</li>
      <li><strong>Sair</strong> – chama <code>sair()</code> de <code>utils.py</code>.</li>
    </ol>
  </li>

  <li><strong><code>menu_filtros()</code></strong>  
    Permite escolher entre:
    <ul>
      <li>Exibir nome completo de todas as pessoas;</li>
      <li>Exibir pessoas maiores de 18 anos;</li>
      <li>Exibir todos os homens;</li>
      <li>Exibir todas as mulheres;</li>
      <li>Voltar ao menu principal.</li>
    </ul>
  </li>

  <li><strong><code>menu_exportacoes()</code></strong>  
    Apresenta opções de exportação:
    <ul>
      <li>Exportar todos os cadastros para <strong>XLSX</strong> – chama <code>exportar_xlsx()</code>;</li>
      <li>Exportar todos os cadastros para <strong>JSON</strong> – chama <code>exportar_JSON()</code>;</li>
      <li>Voltar ao menu principal.</li>
    </ul>
    Em ambos os casos, o usuário pode escolher o nome do arquivo a ser gerado.
  </li>

  <li><strong><code>menu_cadastro()</code></strong>  
    Menu específico para atuar sobre a pessoa previamente encontrada em <code>lista_pesquisa</code>:
    <ul>
      <li><strong>Editar cadastro</strong> – chama <code>editar_cadastro()</code>;</li>
      <li><strong>Excluir cadastro</strong> – chama <code>excluir_cadastro()</code>;</li>
      <li><strong>Voltar para o menu principal</strong> – limpando a lista de pesquisa.</li>
    </ul>
  </li>

  <li><strong><code>editar_cadastro()</code></strong>  
    Permite alterar:
    <ul>
      <li>Nome;</li>
      <li>Sobrenome;</li>
      <li>Data de nascimento (recalcula a idade);</li>
      <li>Sexo.</li>
    </ul>
    Após a edição, retorna ao menu principal.
  </li>

  <li><strong><code>excluir_cadastro()</code></strong>  
    Mostra os dados da pessoa, pede confirmação e, se confirmado:
    <ul>
      <li>Remove a pessoa de <code>lista_dicionarios</code>;</li>
      <li>Remove a idade correspondente de <code>lista_idades</code>;</li>
      <li>Exibe mensagem de sucesso e retorna ao menu de cadastro.</li>
    </ul>
  </li>
</ul>

<hr>

<h3><code>requirements.txt</code> – Dependências</h3>
<p>
  Lista as bibliotecas necessárias para rodar o projeto e/ou empacotá-lo.  
  Algumas das principais:
</p>
<ul>
  <li><strong>openpyxl</strong> – geração de arquivos <code>.xlsx</code> (usado diretamente no projeto);</li>
  <li><strong>pyinstaller</strong> e <strong>pyinstaller-hooks-contrib</strong> – empacotamento em executáveis;</li>
  <li><strong>PyAutoGUI</strong>, <strong>keyboard</strong>, etc. – bibliotecas de automação e interação com o sistema operacional (não usadas diretamente no fluxo atual, mas úteis em extensões futuras).</li>
</ul>

<hr>

<h2 id="exportacao">📤 Exportação de dados</h2>
<p>
  A exportação é feita a partir da opção <strong>"Opções de exportações"</strong> do menu principal:
</p>

<ul>
  <li><strong>Exportar para XLSX</strong>
    <ul>
      <li>Gera uma planilha com uma linha de cabeçalho e uma linha por cadastro;</li>
      <li>Ideal para abrir no Excel, LibreOffice ou Google Sheets.</li>
    </ul>
  </li>
  <li><strong>Exportar para JSON</strong>
    <ul>
      <li>Gera um arquivo JSON legível, com indentação;</li>
      <li>Útil para integrações com outras aplicações ou APIs.</li>
    </ul>
  </li>
</ul>

<hr>

<h2 id="melhorias">💡 Possíveis melhorias</h2>
<ul>
  <li>Persistir dados em arquivo (CSV/JSON/SQLite) para não perder os cadastros ao fechar o programa;</li>
  <li>Adicionar validações mais robustas (por exemplo, impedir nomes vazios);</li>
  <li>Internacionalização (suporte a outros idiomas);</li>
  <li>Interface gráfica (Tkinter, PyQt ou web);</li>
  <li>Testes automatizados para as funções críticas (cálculo de idade, filtros, etc.).</li>
</ul>

<hr>

<h2 id="licenca">📄 Licença</h2>
<p>
  Este projeto pode ser utilizado livremente para fins de estudo e aprendizado.  
  Ajuste este texto conforme a licença que você desejar adotar (MIT, GPL, etc.).
</p>
