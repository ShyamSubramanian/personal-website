import logging
import logging.config
import os
import re
from collections import defaultdict

import yaml

# TODO: Add configurable loggers with multiple log handlers


def init_logger():
    log_file_dir = os.path.dirname(__file__)
    log_file = os.path.join(log_file_dir, "config.yaml")
    mapping = defaultdict(lambda: "")
    mapping["WEBAPP_LOGLEVEL"] = "INFO"
    config = parse_config(log_file, None, mapping)
    logging.config.dictConfig(config)


def parse_config(path=None, data=None, mapping=None, tag="!ENV"):
    pattern = re.compile(r".*?\${(\w+)}.*?")
    mapping = mapping if mapping else {}
    loader = yaml.SafeLoader

    loader.add_implicit_resolver(tag, pattern, None)

    def constructor_env_variables(loader, node):
        value = loader.construct_scalar(node)
        match = pattern.findall(value)
        if match:
            full_value = value
            for g in match:
                full_value = full_value.replace(
                    f"${{{g}}}", os.environ.get(g, mapping[g])
                )
            return full_value
        return value

    loader.add_constructor(tag, constructor_env_variables)

    if path:
        with open(path) as conf_data:
            return yaml.load(conf_data, Loader=loader)
    elif data:
        return yaml.load(data, Loader=loader)
    else:
        msg = "Either a path or data should be defined as input"
        raise ValueError(msg)


class LoggerMixin:
    def debug(self, msg, *args, fmt_args=None, **kwargs):
        return self.logger.debug(self._format_log_msg(msg, fmt_args), *args, **kwargs)

    def info(self, msg, *args, fmt_args=None, **kwargs):
        return self.logger.info(self._format_log_msg(msg, fmt_args), *args, **kwargs)

    def warning(self, msg, *args, fmt_args=None, **kwargs):
        return self.logger.warning(self._format_log_msg(msg, fmt_args), *args, **kwargs)

    def error(self, msg, *args, fmt_args=None, **kwargs):
        return self.logger.error(self._format_log_msg(msg, fmt_args), *args, **kwargs)

    def critical(self, msg, *args, fmt_args=None, **kwargs):
        return self.logger.critical(
            self._format_log_msg(msg, fmt_args), *args, **kwargs
        )
