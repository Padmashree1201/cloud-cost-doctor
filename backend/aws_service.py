import boto3

ec2 = boto3.client('ec2')

def get_instances():

    response = ec2.describe_instances()

    data=[]

    for reservation in response['Reservations']:
        for instance in reservation['Instances']:

            data.append({
                "id":instance["InstanceId"],
                "state":instance["State"]["Name"]
            })

    return data