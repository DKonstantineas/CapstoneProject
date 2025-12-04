import sys
import os

from lib import Utils
from lib.logger import Log4j

if __name__ == '__main__':
    # Default values
    default_env = "LOCAL"
    default_load_date = "2025-12-03"
    
    # Get arguments or use defaults
    if len(sys.argv) >= 3:
        job_run_env = sys.argv[1].upper()
        load_date = sys.argv[2]
    else:
        print(f"Note: Using default values (env={default_env}, date={default_load_date})")
        print("To specify: python sbdl_main.py {local,qa,prod} {load_date}")
        job_run_env = default_env
        load_date = default_load_date
    
    # Create Spark session and logger
    spark = Utils.get_spark_session(job_run_env)
    logger = Log4j(spark)

    logger.info("Finished creating Spark Session")