git init
echo "dosya ismi?"
read dosya_ismi
git add $dosya_ismi
git commit -m "ilk commit"
git branch -M main
echo "repo?"
read repo
git remote add origin $repo
git push -u origin main