import requests
import pandas as pd
import os
from dotenv import load_dotenv


class DadosRepositorios:

    def __init__(self, owner):
        load_dotenv(dotenv_path=os.path.join('pipeline_api_github/', '.env'))
        self.owner = owner
        self.api_base_url = 'https://api.github.com'
        self.access_token= os.getenv('GITHUB_TOKEN')
        self.headers = {'Authorization':'Bearer ' + self.access_token,
                        'X-GitHub-Api-Version': '2022-11-28'}

    def lista_repositorios(self):
        repos_list = []

        for page_num in range(1, 20):
            try:
                url = f'{self.api_base_url}/users/{self.owner}/repos?page={page_num}'
                response = requests.get(url, headers=self.headers)
                repos_list.append(response.json())
            except:
                repos_list.append(None)
        
        return repos_list
    
    def nomes_repos(self, repos_list):
        repo_names=[]
        for page in repos_list:
            for repo in page:
                try:
                    repo_names.append(repo['name'])
                except:
                    pass

        return repo_names
    
    def nomes_linguagens(self, repos_list):
        repo_languages=[]
        for page in repos_list:
            for repo in page:
                try:
                    repo_languages.append(repo['language'])
                except:
                    pass

        return repo_languages
    
    def cria_df_linguagens(self):

        repositorios = self.lista_repositorios()
        nomes = self.nomes_repos(repositorios)
        linguagens = self.nomes_linguagens(repositorios)

        dados = pd.DataFrame()
        dados['repository_name'] = nomes
        dados['language'] = linguagens

        return dados  



#criando os dataframes com pandas
amazon_rep = DadosRepositorios('amzn')
ling_mais_usadas_amzn = amazon_rep.cria_df_linguagens()
print(f'amazon: {ling_mais_usadas_amzn.shape[0]} \n')

netflix_rep = DadosRepositorios('netflix')
ling_mais_usadas_netflix = netflix_rep.cria_df_linguagens()
print(f'netflix: {ling_mais_usadas_netflix.shape[0]} \n')

spotify_rep = DadosRepositorios('spotify')
ling_mais_usadas_spotify = spotify_rep.cria_df_linguagens()
print(f'sportify: {ling_mais_usadas_spotify.shape[0]} \n')


#Salvando os dados 
path_saida = 'pipeline_api_github/data_processed/'
ling_mais_usadas_amzn.to_csv(f'{path_saida}linguagens_amzn.csv')
ling_mais_usadas_netflix.to_csv(f'{path_saida}linguagens_netflix.csv')
ling_mais_usadas_spotify.to_csv(f'{path_saida}linguagens_spotify.csv')