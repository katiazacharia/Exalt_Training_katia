from ReportBuilder import ReportBuilder 


def main():

        report = (ReportBuilder()
                .title("Monthly Report")
                .has_toc(True)
                .has_data(True)
                .has_chart(False)
                #.has_appendix(False)
                .build())

        report.show()


if __name__ == "__main__":
    main()