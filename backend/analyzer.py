def analyze_resources(instances):

    recommendations=[]

    for instance in instances:

        if instance["state"]=="stopped":

            recommendations.append(
            {
                "resource":instance["id"],
                "action":"Delete Instance",
                "saving":"$15/month"
            })

    return recommendations