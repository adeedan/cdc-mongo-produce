import configparser
from config import config_encr as e

def create_config():
    config = configparser.ConfigParser()
    host = e.encrypt_message("localhost: 9092")
    mongo_client = e.encrypt_message('mongodb+srv://adeedan95:adeedan95@cluster0.oclp0aa.mongodb.net/')
    config['Mongo'] = {'connection':mongo_client,
                       'db_name':'Park_collection',
                       'collection':'Park_Master'}

    config['Kafka'] = {'host':host}

    # Write the configuration to a file
    with open('config.ini', 'w') as configfile:
        config.write(configfile)

if __name__ == "__main__":
    create_config()