commands to setup the ec2
-------------------------

We are cloning the repo, setting it as a service in ubuntu so that even if the instance is restarted, the API automatically runs
    -  git clone https://github.com/adarshvs6665/sherine-prediction-server.git
    -  sudo yum install -y git
    -  ls
    -  cd sherine-prediction-server/
    -  ls
    -  sudo yum install -y python3-pip
    -  pip3 install -r requirements.txt 
    -  sudo nano /etc/systemd/system/sherine.service
    -  paste this code

            [Unit]
            Description=Prediction Flask API
            After=network.target

            [Service]
            User=ec2-user
            WorkingDirectory=/home/ec2-user/sherine-prediction-server
            ExecStart=/home/ec2-user/.local/bin/gunicorn -w 4 -b 0.0.0.0:5002 app:app
            Restart=always

            [Install]
            WantedBy=multi-user.target

    -  sudo systemctl daemon-reload
    -  sudo systemctl enable sherine
    -  sudo systemctl start sherine
