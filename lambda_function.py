# Cria o arquivo Python (grava_db.py) no diretório atual.

import json
import os
import boto3

# O handler esperado pelo comando create-function é 'grava_db.lambda_handler'
def lambda_handler(event, context):
    print("--- Função Lambda ProcessarNotasFiscais Acionada ---")
    
    # 1. Simulação da leitura de um evento S3 (Se for um evento S3, você leria o bucket/key aqui)
    try:
        bucket = event['Records'][0]['s3']['bucket']['name']
        key = event['Records'][0]['s3']['object']['key']
        print(f"Arquivo recebido: s3://{bucket}/{key}")
    except (KeyError, IndexError):
        # Para testes manuais ou eventos não S3
        bucket = "N/A"
        key = "N/A"
        print("Evento não é S3 ou formato inesperado. Prosseguindo com dados mockados.")

    # 2. Simulação da Extração e Transformação de Dados
    dados_extraidos = {
        'ID': '12345',
        'Valor': 150.75,
        'BucketOrigem': bucket,
        'ChaveArquivo': key
    }
    
    # 3. Simulação da Gravação no DynamoDB
    # IMPORTANTE: No LocalStack, o endpoint precisa ser configurado no código.
    # Usaremos a variável de ambiente AWS_ENDPOINT_URL para garantir compatibilidade.
    dynamodb = boto3.resource(
        'dynamodb',
        endpoint_url='http://localhost:4566',
        region_name='us-east-1' # Região padrão do LocalStack
    )
    
    tabela = dynamodb.Table('TabelaDados') # Supondo que TabelaDados já foi criada
    
    try:
        tabela.put_item(Item=dados_extraidos)
        print("Dados gravados com sucesso no DynamoDB.")
        return {
            'statusCode': 200,
            'body': json.dumps({'message': 'Processamento e Gravação concluídos', 'data': dados_extraidos})
        }
    except Exception as e:
        print(f"Erro ao gravar no DynamoDB: {e}")
        return {
            'statusCode': 500,
            'body': json.dumps(f"Erro no processamento: {str(e)}")
        }
#| Out-File -FilePath grava_db.py -Encoding UTF8