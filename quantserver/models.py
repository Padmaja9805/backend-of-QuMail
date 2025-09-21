from django.db import models

class Users(models.Model):
    name = models.CharField(max_length=100)
    username = models.CharField(max_length=100, primary_key=True)  # primary key is unique by default
    public_key = models.TextField()  # increase length to store full base64 key
    salt = models.CharField(max_length=50)
    hashed_password = models.CharField(max_length=64)

    def __str__(self):
        return self.username


class Emails(models.Model):
    sender = models.ForeignKey(
        "Users", on_delete=models.CASCADE, related_name="wrote", to_field="username"
    )
    reciever = models.ForeignKey(
        "Users", on_delete=models.CASCADE, related_name="recieved", to_field="username"
    )
    datetime_of_arrival = models.DateTimeField()
    encrypted_subject = models.TextField()
    encrypted_body = models.TextField()
    synced = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.sender} -> {self.reciever} at {self.datetime_of_arrival}"
