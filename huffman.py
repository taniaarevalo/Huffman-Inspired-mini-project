from bytestream import *

class HuffmanTree:
  def __init__(self, freq: int, char: str = None, left = None, right = None):
    self.char = char
    self.freq = freq
    self.left = left
    self.right = right

  def __repr__(self):
    # N'hésitez pas à modifier cette fonction
    return f"({self.char}:{self.freq})"
  
  #getters
  def getFreq(self):
    return self.freq
  
  def getChar(self):
    return self.char
  
  def getLeft(self):
    return self.left
  
  def getRight(self):
    return self.right

  #trier une liste de instances de class HuffmanTree (plus grande fréquence derrière)
  def __lt__(self, other):
    return self.freq < other.freq


def build_freqs(text: str) -> dict[str, int]:
  frequences = {}
  for car in text:
    # si le caractère se trouve déjà dans le dictionnaire, nous incrémentons sa fréquence
    if car in frequences.keys():
      frequences[car] += 1
    # sinon nous rajoutons cette fréquence
    else:
      frequences[car] = 1
  return frequences


def build_huffman_tree(freqs: dict[str, int]) -> HuffmanTree:
  #liste contenant les feuilles, noeud initial
  feuilles = []

  for c, f in freqs.items():
    feuille = HuffmanTree(f, c)
    feuilles.append(feuille)

  feuilles.sort() # organisation en sorte que les plus grandes fréquences soient derrière

  indice = 0 # premier élément
  freq_actuelle = feuilles[indice].getFreq() #première fréquence 
  while len(feuilles) > 1:

    # cas où les fréquences sont les mêmes
    if freq_actuelle == feuilles[indice+1].getFreq():

      # nouvelle feuille, indices vidés, insertion 
      feuille = HuffmanTree(freq_actuelle + feuilles[indice+1].getFreq(), None, feuilles[indice], feuilles[indice+1])
      feuilles.pop(indice+1)
      feuilles.pop(indice)
      feuilles.insert(indice, feuille)

      # ordre de fréquences (plus petite devant)
      feuilles.sort()

      # nouvelle première fréquence 
      freq_actuelle = feuilles[indice].getFreq()
    
    # cas où elles sont différentes
    else:
      feuille = HuffmanTree(freq_actuelle + feuilles[indice+1].getFreq(), None, feuilles[indice], feuilles[indice+1])
      feuilles.pop(indice+1)
      feuilles.pop(indice)
      feuilles.insert(indice, feuille)

      feuilles.sort()

      freq_actuelle = feuilles[indice].getFreq()    
            
  return feuilles[0] # premier élément de la liste est l'arbre Huffman


def prefixe_codage(codages, codage, tree):

  if tree is None:
    return
  
  # si il y a un caractère à gauche, nous rajoutons 0 au codage (qui sera complet) et 
  # celui-ci ainsi que le caractère seront rajoutés dans le dictionnaire de codages
  if tree.getLeft().getChar() is not None:
    codage += "0"
    codages[tree.getLeft().getChar()] = codage
    codage = codage[:-1] # nous enlevons ce qui a été ajouté

  # sinon nous rajoutons 0 et appelons de nouveau la fonction en avancant dans la branche gauche
  else:
    codage += "0"
    prefixe_codage(codages, codage, tree.getLeft())
    codage = codage[:-1]
  
  # même procédé, mais en rajoutant 1 et passant à la branche droite
  if tree.getRight().getChar() is not None:
    codage += "1"
    codages[tree.getRight().getChar()] = codage
    codage = codage[:-1]
  else:
    codage += "1"
    prefixe_codage(codages, codage, tree.getRight())
    codage = codage[:-1]


def build_encodings(tree: HuffmanTree) -> dict[str, str]:
  codages = {}
  codage = ""

  # parcours préfixe pour annoter les différents codages
  prefixe_codage(codages, codage, tree)

  return codages


def huffman_encode(plain: str, tree: HuffmanTree) -> bytes:
  encodings = build_encodings(tree)

  compressed = ""

  # pour chaque lettre dans la phrase, nous regardons le caractère et son codage dans le dictionnaire
  for lettre in plain:
    for car, code in encodings.items():
      if lettre == car:
        # pour chaque lettre dans rajoutons son codage dans "compressed"
        compressed+=code
        continue
      
  return bin2bytes(compressed)


def huffman_decode(bytestream: bytes, tree: HuffmanTree) -> str:
  compressed = bytes2bin(bytestream)

  plain = "" 
  branche = tree # exemplaire originel

  # pour chaque numéro dans la chaine nous ragrdons si c'est un 0 ou un 1
  for code in compressed:

    if code == "0":
      # si c'est un 0 et que son prochain noeud ne contient pas de caractère, nous avançons dans la branche gauche
      if branche.getLeft().getChar() is None:
        branche = branche.getLeft()
      # sinon nous rajoutons le caractère dans la feuille à "plain" et nous remontons jusqu'à la racine
      else:
        plain += branche.getLeft().getChar()
        branche = tree

    else: # même procédé mais avec le code 1 et la branche droite
      if branche.getRight().getChar() is None:
        branche = branche.getRight()
      else:
        plain += branche.getRight().getChar()
        branche = tree

  return plain


def main():
  print("Si vous voulez transformer un texte en codage binaire d'arbre Huffman, écrivez le ici: ")
  texte = input()
  dicco_texte = build_freqs(texte)
  huf_tree = build_huffman_tree(dicco_texte)
  print("Voici votre code binaire:")
  print(huffman_encode(texte, huf_tree))

if __name__ == '__main__':
    main()
