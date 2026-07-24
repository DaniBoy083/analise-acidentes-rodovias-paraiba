# Segurança

O projeto trabalha apenas com dados públicos e não exige credenciais.

## Princípios aplicados

- Entradas aceitas apenas em extensões previamente autorizadas;
- Limite de tamanho para arquivos de entrada;
- Validação de colunas obrigatórias antes do processamento;
- Escrita atômica dos artefatos;
- Bloqueio de escrita fora da raiz do projeto;
- Ausência de execução dinâmica de código;
- Ausência de macros em arquivos de saída;
- Dependências com intervalos de versões definidos;
- Workflow de análise estática e testes.

## Comunicação de problemas

Não publique arquivos com dados pessoais ou credenciais. Caso o projeto seja
expandido para fontes privadas, use variáveis de ambiente e um gerenciador de
segredos.
