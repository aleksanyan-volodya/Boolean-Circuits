#!/bin/bash

# Chemin vers le dossier à vérifier
dossier="./.venv"

echo -n -e "\033[96mLe dossier \"$dossier\" "
if [ -e "$dossier" ]; then
    echo -e "a été trouvé.\033[0m"
else
    echo -e "n'a pas été trouvé.\033[0m"
    echo -n -e "\033[96mCréation de l'environnement : . . .\033[0m"
    python3 -m venv .venv || {
        echo -e "\x1b[6D\033[91mErreur lors de la création de l'environnement.\033[0m"
        return 1
    } && echo -e "\x1b[6D\033[92mFait !"
fi

env=$(dirname $(dirname $(which python3)))
if ! [[ "$env" == *"/.venv" ]]; then
    echo -n -e "\033[96mActivation de l'environnement : . . .\033[0m"
    if [[ "${BASH_SOURCE[0]}" == "${0}" ]]; then
        {
            echo -e "\033[5D\033[91mERREUR !\nIl faut faire : \033[93msource ./env.sh\033[0m"
            return 1
        }
    else
        source ./.venv/bin/activate || {
            echo -e "\x1b[6D\033[91mErreur lors de l'activation de l'environnement.\033[0m"
            return 1
        } && echo -e "\033[5D\033[92mFait !\033[0m(il faut faire \033[93mdeactivate\033[0m pour en sortir)\n"
    fi
else
    echo -e "\033[92mEnvironement déjà actif\033[0m"
fi

echo -e "\033[96mMettre à jour les paquets ? (o/n) [default : no]\033[0m"
read -r choice

if  [ "$choice" != "y" ] &&
    [ "$choice" != "Y" ] &&
    [ "$choice" != "yes" ] &&
    [ "$choice" != "Yes" ] &&
    [ "$choice" != "o" ] &&
    [ "$choice" != "O" ] &&
    [ "$choice" != "oui" ] &&
    [ "$choice" != "Oui" ]; then 
    return 
fi
echo -e "\033[96mVérification des dépendances\033[0m"
echo -n -e "\033[96m(prend un peu de temps)\033[0m\r"

freeze=$(mktemp)
python3 -m pip freeze >"$freeze"
requi=$(cat requirements.txt)
tmpfile_err=$(mktemp)

if [ "$(cat "$freeze")" != "$requi" ]; then
    echo -e "\033[96mIl y a eu des changements dans les dépendances : \033[0m"
    diff -u "$freeze" requirements.txt
    echo -e "\033[96mInstallation...\033[0m"
    packages_to_install=$(comm -13 <(sort "$freeze") <(sort requirements.txt))
    if [ -n "$packages_to_install" ]; then
        python3 -m pip install $(echo "$packages_to_install")
        if [ $? -eq 0 ]; then
            echo -e "\033[92mDépendances installées avec succès!\033[0m"
        else
            echo -e "\x1b[6D\033[91mErreur lors de l'installation des dépendances.\033[0m"
        fi
    else
        echo -e "\033[92mAucune dépendance à installer.\033[0m"
    fi

    echo -e "\033[96mDésinstallation...\033[0m"
    packages_to_uninstall=$(comm -23 <(sort "$freeze") <(sort requirements.txt))
    if [ -n "$packages_to_uninstall" ]; then
        python3 -m pip uninstall -y $(echo "$packages_to_uninstall")
        if [ $? -eq 0 ]; then
            echo -e "\033[92mDépendances désinstallées avec succès!\033[0m"
        else
            echo -e "\x1b[6D\033[91mErreur lors de la désinstallation des dépendances.\033[0m"
        fi
    else
        echo -e "\033[92mAucune dépendance à désinstaller.\033[0m"
    fi

else
    echo -e "\033[92mRien n'a changé !\033[0K\033[0m"
fi

# Supprimer les fichiers temporaires
rm "$tmpfile_err" "$freeze"
