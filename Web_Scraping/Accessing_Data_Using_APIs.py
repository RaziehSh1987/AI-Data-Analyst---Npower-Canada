"""Job posting counts by location and skill — IBM Skills Network lab adaptation."""
import requests
from openpyxl import Workbook

API_URL = 'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DA0321EN-SkillsNetwork/labs/module%201/Accessing%20Data%20Using%20APIs/jobs.json'
SKILLS = ['C', 'C#', 'C++', 'Java', 'JavaScript', 'Python', 'Scala', 'Oracle', 'SQL Server', 'MySQL Server', 'PostgreSQL', 'MongoDB']


def get_number_of_jobs_L(location, jobs):
    return sum(location.casefold() in str(job.get('Location') or '').casefold() for job in jobs), location


def get_number_of_jobs_T(technology, jobs):
    # Match complete skill tokens rather than substrings (e.g. Java vs JavaScript).
    return sum(technology.casefold() in {s.strip().casefold() for s in str(job.get('Key Skills') or '').split(',')} for job in jobs), technology


def main():
    response = requests.get(API_URL, timeout=60)
    response.raise_for_status()
    jobs = response.json()
    locations = sorted({job['Location'] for job in jobs if job.get('Location')})
    wb = Workbook()
    ws = wb.active
    ws.title = 'Locations'
    ws.append(['Location', 'Number of Jobs'])
    for loc in locations:
        ws.append([loc, get_number_of_jobs_L(loc, jobs)[0]])
    ws_skills = wb.create_sheet('Skills')
    ws_skills.append(['Skill', 'Number of Jobs'])
    for skill in SKILLS:
        ws_skills.append([skill, get_number_of_jobs_T(skill, jobs)[0]])
    wb.save('job-postings.xlsx')


if __name__ == '__main__':
    main()
