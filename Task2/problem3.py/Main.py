#this one is observer design pattern, because when a specific thing happens we need to notify the subscribers,
# and they will behave as needed
from FileUploader import FileUploader
from EmailObserver import EmailObserver
from LoggerObserver import LoggerObserver
from DashboardObserver import DashboardObserver
class Main:

    def run():
        uploader = FileUploader()

        uploader.attach(EmailObserver())
        uploader.attach(LoggerObserver())
        uploader.attach(DashboardObserver())

        uploader.upload_file("katia", "report.pdf")

    run()