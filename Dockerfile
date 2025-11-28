FROM python:3.12-slim
LABEL org.opencontainers.image.authors="kombebom@gmail.com"
COPY student_age.py .
RUN apt-get update 
RUN apt-get update -y
RUN pip install flask flask_httpauth 
RUN mkdir /data
EXPOSE 5000
#ENV student_age_file_path="/data/student_age.json" 
CMD [ "python", "./student_age.py" ]
VOLUME /home/clement/student-list /data/
