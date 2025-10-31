# Projeto-AWS-Final
## AWS Serverless: Processamento e Exposição de Dados Assíncronos
Este projeto final demonstra a implementação de uma arquitetura serverless na cloud AWS, replicada localmente usando Docker e LocalStack, focando no processamento assíncrono de arquivos e exposição de dados via API REST. 
A solução abrange Amazon S3, AWS Lambda, Amazon DynamoDB e Amazon API Gateway.
O projeto é dividido em dois fluxos principais: Ingestão/Processamento e Consulta/Exposição.
### Fluxo de Ingestão e Processamento
  - Gatilho (S3 Upload): O usuário faz o upload de um arquivo no Bucket: notas-fiscais-upload (S3).
  - Notificação e Acionamento: O evento de criação do objeto no S3 notifica e aciona o AWS Lambda ($LambdaProcessor$).
  - Processamento de Dados : A função Lambda lê o arquivo, extrai e transforma as informações, e as persiste na tabela DynamoDB ($TabelaDados$).
  - Armazenamento (DynamoDB): O DynamoDB armazena os dados processados para consulta futura.

### Fluxo de Consulta e Exposição
  - Exposição da API (API Gateway): O Amazon API Gateway expõe o endpoint REST.
  - Consulta (API Gateway $\rightarrow$ Lambda): Uma requisição HTTP ao API Gateway invoca o AWS Lambda .
  - Recuperação de Dados : O Lambda consulta o DynamoDB, recupera os dados solicitados e os retorna em formato JSON via API Gateway. 

![Figura](imagem/desenho_arquitetura.jpg)

## Ambiente de Desenvolvimento Local (Docker e LocalStack)
Para desenvolver e testar o projeto sem custos e isolado da nuvem AWS, foram utilizados Docker e LocalStack.
![docker](imagem/docker.jpg)

![localstack](imagem/localstack.jpg)

Após a execução dos comandos que etao disponiveis no arquivo [comandos](comandos.txt) e foram gerados no ambiente local os serviços necessários para a simulção. 

[Lambda](imagem/lambda .jpg)

[Api_geteway](imagem/apigateway_tela.jpg)

Este projeto de arquitetura serverless, replicado em nosso ambiente de desenvolvimento com Docker e LocalStack, representa mais do que apenas a integração bem-sucedida de serviços AWS como S3, Lambda, DynamoDB e API Gateway. Ele é um testemunho da robustez do processamento assíncrono e do valor inestimável da automação no desenvolvimento de software moderno.

A arquitetura implementada, onde um upload no S3 dispara de forma assíncrona uma função Lambda para processar e persistir dados no DynamoDB, ilustra perfeitamente a eficiência do paradigma serverless. Esse desacoplamento de serviços não só elimina gargalos e picos de tráfego, como também garante que o processamento de dados ocorra em segundo plano, liberando o usuário e otimizando o uso de recursos, pagando-se apenas pelo tempo de execução. A exposição final dos dados via API Gateway e uma segunda função Lambda reforça a capacidade da AWS de construir backends completos e escaláveis com pouquíssimo esforço de infraestrutura.

A jornada para a conclusão deste projeto foi profundamente enriquecedora, marcada por um ciclo de aprendizado intenso através da superação de erros práticos. Erros iniciais de configuração de endpoints, problemas de path do awslocal, falhas no protocolo HTTP/HTTPS e a correção de runtimes Python nos guiaram em uma depuração detalhada e gratificante. Cada bug se transformou em uma lição, aprofundando nossa compreensão sobre:

A Complexidade do Ambiente Local: Entender como o LocalStack simula a AWS e como o awslocal se comporta no PowerShell, especialmente as sutilezas da variável de ambiente PATH e a necessidade do protocolo http://, foi um desafio que consolidou nosso conhecimento em tooling.

A Configuração das Integrações: A precisão exigida na configuração de gatilhos S3 para o Lambda e na integração do API Gateway com o DynamoDB ressaltou a importância da exatidão na sintaxe da infraestrutura como código.



