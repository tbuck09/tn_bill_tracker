from dataclasses import dataclass
from typing import List
from os import environ
from dotenv import load_dotenv
from _args import args as cli_args

load_dotenv(override=True)


@dataclass
class configSettings:
    env_name: str
    arg_name: str
    config_name: str
    required: bool

@dataclass
class Config:
    general_assembly: str = None
    bill_number: str = None
    chamber: str = None
    tracking_cache_path = "."

def get_configs(args: List[configSettings]):
    config = Config()
    for arg in args:
        options = [getattr(cli_args, arg.arg_name, None), environ.get(arg.env_name)]
        value =  next(opt for opt in options if opt is not None)
        if value:
            value = clean_value(arg = arg, value = value)
            setattr(config, arg.config_name, value)
        else:
            raise ValueError(f"Missing required config: {arg}")

    return config

def clean_value(arg: configSettings, value: str):
    value = value        
    if arg.config_name == "chamber":
        value = clean_chamber(value)

    return value

def clean_chamber(value: str):
    chamber = None

    if value.lower()[0] == "h":
        chamber = "house"
    elif value.lower()[0] == "s":
        chamber = "senate"

    if not chamber:
        raise ValueError(f"Invalid chamber: {value}")

    return chamber

GENERAL_ASSEMBLY = configSettings(env_name = "GENERAL_ASSEMBLY", arg_name= "general_assembly", config_name = "general_assembly", required = True)
BILL_NUMBER = configSettings(env_name = "BILL_NUMBER", arg_name= "bill_number", config_name = "bill_number", required = True)
CHAMBER = configSettings(env_name = "CHAMBER", arg_name= "chamber", config_name = "chamber", required = True)
TRACKING_CACHE_PATH = configSettings(env_name="TRACKING_CACHE_PATH", arg_name = "", config_name = "tracking_cache_path", required = False)

args = [GENERAL_ASSEMBLY, BILL_NUMBER, CHAMBER, TRACKING_CACHE_PATH]

configs = get_configs(args)
