commands to setup the ec2
-------------------------
    1  git clone https://github.com/adarshvs6665/sirin-prediction-server.git
    2  sudo yum install -y git
    3  git clone https://github.com/adarshvs6665/sirin-prediction-server.git
    4  ls
    5  cd sirin-prediction-server/
    6  ls
    7  sudo yum install -y python3-pip
    8  pip3 install -r requirements.txt 
    9  sudo nano /etc/systemd/system/sirin.service
    10 paste this code

            [Unit]
            Description=Prediction Flask API
            After=network.target

            [Service]
            User=ec2-user
            WorkingDirectory=/home/ec2-user/sirin-prediction-server
            ExecStart=/usr/local/bin/gunicorn -w 4 -b 0.0.0.0:5002 app:app
            Restart=always

            [Install]
            WantedBy=multi-user.target

    11 sudo systemctl daemon-reload
    12 sudo systemctl enable sirin
    13 sudo systemctl start sirin
