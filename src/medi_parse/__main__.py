"""Command line: python -m medi_parse {data,train,eval,errors,serve}."""

import argparse


def main() -> None:
    parser = argparse.ArgumentParser(prog="medi_parse")
    parser.add_argument("command", choices=("data", "train", "eval", "errors", "serve"))
    command = parser.parse_args().command
    if command == "data":
        from medi_parse.data.generate import generate

        generate()
    elif command == "train":
        from medi_parse.train import train

        train()
    elif command == "eval":
        from medi_parse.evaluation.run import evaluate

        evaluate()
    elif command == "errors":
        from medi_parse.evaluation.errors import analyse

        analyse()
    else:
        import uvicorn

        uvicorn.run("medi_parse.api:app", host="127.0.0.1", port=8000)


if __name__ == "__main__":
    main()
