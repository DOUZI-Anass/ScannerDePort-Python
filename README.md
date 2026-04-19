# Python-ScannerDePort
![Python](https://img.shields.io/badge/Python-3.x-blue)
![Status](https://img.shields.io/badge/Status-Completed-green)
![Project](https://img.shields.io/badge/Project-Personal-orange)
![License](https://img.shields.io/badge/License-Educational-lightgrey)

## Description
Ce projet personnel est un scanner de ports développé en Python.  
Il permet d’analyser une machine à partir d’une adresse IP ou d’un nom de domaine afin d’identifier les ports ouverts sur une plage définie par l’utilisateur.

Ce projet a été réalisé dans un objectif d’apprentissage des bases du réseau et de Python, notamment :
- l’utilisation des sockets
- la résolution DNS
- la gestion des entrées utilisateur
- la programmation concurrente (multithreading)

---

## Fonctionnalités

- Scan de ports sur une plage définie
- Support des adresses IP et des noms de domaine
- Résolution automatique de domaine en adresse IP
- Validation des entrées utilisateur
- Scan accéléré avec multithreading
- Affichage des ports ouverts avec services connus
- Mesure du temps d’exécution

---

## Technologies utilisées

- Python 3
- socket
- concurrent.futures (ThreadPoolExecutor)
- time
