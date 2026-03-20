## Configuração do Kaggle

Para baixar o dataset automaticamente via `setup/kaggle_download.py`, você precisa de uma conta no Kaggle e do arquivo de credenciais `kaggle.json`.

### Passo a passo

1. Acesse [kaggle.com](https://www.kaggle.com) e faça login
2. Vá em **Settings → API → Create New Token**
3. O arquivo `kaggle.json` será baixado automaticamente
4. Mova o arquivo para o local correto:

**Windows:**
```
C:\Users\seu_usuario\.kaggle\kaggle.json
```

**Linux / Mac:**
```
~/.kaggle/kaggle.json
```

5. No Linux/Mac, ajuste as permissões:
```bash
chmod 600 ~/.kaggle/kaggle.json
```

Após isso, execute:
```bash
python setup/kaggle_download.py
```

---