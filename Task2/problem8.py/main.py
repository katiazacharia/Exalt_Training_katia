from RequestHandler import RequestHandler
from LoggingDecorator import LoggingDecorator
from AuthDecorator import AuthDecorator
from RateLimitDecorator import RateLimitDecorator


def main():
    h1=RequestHandler()
    h1=LoggingDecorator(RequestHandler())
    h1=AuthDecorator(LoggingDecorator(RequestHandler()))
    h1.handle()

if __name__=="__main__":
    main()