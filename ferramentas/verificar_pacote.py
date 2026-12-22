"""Confere a presença e a integridade de cada arquivo distribuído com a versão 2.10."""
from pathlib import Path
import hashlib
import sys

raiz = Path(__file__).resolve().parents[1]


def main():
    linhas = (raiz / 'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines()
    falhas, vistos = [], set()
    for linha in linhas:
        digest, nome = linha.split('  ', 1)
        arquivo = (raiz / nome).resolve()
        if nome in vistos or not arquivo.is_relative_to(raiz) or not arquivo.is_file():
            falhas.append(nome)
        else:
            with arquivo.open('rb') as f:
                if hashlib.file_digest(f, 'sha256').hexdigest() != digest:
                    falhas.append(nome)
        vistos.add(nome)
    if not linhas or falhas:
        sys.exit('Faltam arquivos ou há divergências. Confira ' + ', '.join(falhas))
    print(f'Integridade conferida em {len(vistos)} arquivos do manifesto.')


if __name__ == '__main__':
    main()
