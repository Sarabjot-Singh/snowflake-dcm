import os
import sys
import yaml
import subprocess
from jinja2 import Template
from collections import defaultdict, deque
from utils.logger import get_logger

logger = get_logger()

def deploy_project(project_name):
    ##############################
    # Load Mainfest
    ##############################

    MANIFEST_PATH = os.path.join(project_name, 'manifest.yml')
    ENVIRONMENT_PATH = os.path.join(project_name, 'environments', 'env.yml')

    with open(MANIFEST_PATH) as f:
        manifest = yaml.safe_load(f)

    env_path = ENVIRONMENT_PATH

    ##############################
    # Load the env.yml
    ##############################

    with open(env_path) as f:
        env = yaml.safe_load(f)

    object_degree = defaultdict(int) 
    # Will store degree of each object, meaning no. of dependencies of each object

    dep_graph = defaultdict(list)
    # Will store dependencies of each object key(object), list of dependecies as value

    for object in manifest['objects']:
        obj_name = object['name']
        depends_on = object.get('depends_on', [])

        if obj_name not in object_degree:
            object_degree[obj_name] = 0

        for dependency in depends_on:
            dep_graph[dependency].append(obj_name)
            object_degree[obj_name] += 1

    queue = deque()
    for object, degree in object_degree.items():
        if degree == 0:
            queue.append(object)

    execution_order = []
    while len(queue):
        curr_object = queue.popleft()
        execution_order.append(curr_object)
        for dependency in dep_graph[curr_object]:
            object_degree[dependency] -= 1

            if object_degree[dependency] == 0:
                queue.append(dependency)


    for folder in execution_order:
        logger.info(f"\nDeploying... {project_name}/{folder}")
        
        for file in os.listdir(os.path.join(project_name, folder)):
            logger.info(file)
            if file.endswith('.sql'):
                file_path = os.path.join(project_name, folder, file)

                # Read file with jinja variables
                with open(file_path) as sql_file:
                    sql_templated = sql_file.read()

                # Apply values with help of jinja2
                sql_rendered = Template(sql_templated).render(**env)

                logger.info('Running Query......')

                command = [
                    "snow",
                    "sql",
                    "-q",
                    sql_rendered,
                    "-c",
                    env['connection']
                ]

                result = subprocess.run(command, capture_output=True, text=True)
                
                if result.stdout:
                    logger.info(result.stdout)

                if result.stderr:
                    logger.info('----Error----', result.stderr)

            
    logger.info('Deployment Complete........')


if __name__ == '__main__':
    project_name = sys.argv[1]
    deploy_project(project_name)