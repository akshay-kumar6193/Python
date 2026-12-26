import logging

logger1 = logging.getLogger("module1")
logger1.setLevel(logging.DEBUG)
logger2 = logging.getLogger("module2")
logger2.setLevel(logging.WARNING)

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt= '%Y-%m-%d %H:%M:%S',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]

)

def add(a,b):
    logger1.info(f"Adding a result {a} + {b}")
    return a+b


def main():
    sum = add(2,3)
    logger1.info(f"Total sum is {sum}")


if __name__ =='__main__':
    main()