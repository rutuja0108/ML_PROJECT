from setuptools import find_packages,setup

def get_requirements(file_path:str)->list[str]:
    '''
    this function will return the list of requirements
    '''
    requirements =[]

    with open(file_path) as file_obj:
        requirements = file_obj.readline()
        requirements = [req.replace("\n", "") for req in requirements]
    
    return requirements

setup(
    name = 'MLPROJECT',
    version='0.0.1',
    author="rutuja",
    author_email='rutujamyakalwar.me@gmail.com',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')
)