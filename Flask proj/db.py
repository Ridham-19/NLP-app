import json


class Database:
    def insert(self,username,email,password):
        with open("users.json",'r') as readfile:
            users = json.load(readfile)

            if email in users:
                return 0
            else:
                users[email] = [username,password]

        with open("users.json",'w') as writefile:
            json.dump(users,writefile)
            return 1

    def search(self,email,password):
        with open("users.json",'r') as readfile:
            users = json.load(readfile)
            if email in users:
                if users[email][1] == password:
                    return users[email][0]

                else :
                    return 0
            else:
                return 0