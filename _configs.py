from dataclasses import dataclass
from typing import List
from os import environ
from dotenv import load_dotenv
from _args import args as cli_args

load_dotenv(override=True)


@dataclass
class configNames:
    env_name: str
    arg_name: str
    config_name: str
    value: any = None

@dataclass
class Config:
    general_assembly: str = None
    bill_number: str = None
    chamber: str = None

def get_configs(args: List[configNames]):
    config = Config()
    for arg in args:
        options = [getattr(cli_args, arg.arg_name), environ.get(arg.env_name)]
        value =  next(opt for opt in options if opt is not None)
        if value:
            arg.value = value
            setattr(config, arg.config_name, value)
        else:
            raise ValueError(f"Missing required config: {arg}")

    return config

GENERAL_ASSEMBLY = configNames(env_name = "GENERAL_ASSEMBLY", arg_name= "general_assembly", config_name = "general_assembly")
BILL_NUMBER = configNames(env_name = "BILL_NUMBER", arg_name= "bill_number", config_name = "bill_number")
CHAMBER = configNames(env_name = "CHAMBER", arg_name= "chamber", config_name = "chamber")

args = [GENERAL_ASSEMBLY, BILL_NUMBER, CHAMBER]

configs = get_configs(args)
