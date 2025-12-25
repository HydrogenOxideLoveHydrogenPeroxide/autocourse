sudo apt update
sudo apt install python3 python3-pip

python3 -m venv parcor
source /home/ubuntu/Desktop/parcor/bin/activate

cd party_course

python3.12 -m venv /home/ubuntu/Desktop/myenv
source /home/ubuntu/Desktop/myenv/bin/activate

tmux new -s screen
tmux attach -t screen

git branch -M main
git remote add origin https://github.com/HydrogenOxideLoveHydrogenPeroxide/autocourse.git
git push -u origin main