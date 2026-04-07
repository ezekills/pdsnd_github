import os
import time
import pandas as pd

CITY_DATA = { 'chicago': 'chicago.csv',
              'new york city': 'new_york_city.csv',
              'washington': 'washington.csv' }
MONTHS = ['january', 'february', 'march', 'april', 'may', 'june']
DAYS = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def get_available_cities():
    """Returns the cities that have a corresponding CSV file in the project."""
    return [
        city for city, file_name in CITY_DATA.items()
        if os.path.exists(os.path.join(BASE_DIR, file_name))
    ]


def handle_empty_df(df, start_time):
    """Handles the case when the DataFrame is empty and prints timing."""
    if df.empty:
        print('No data available for the selected filters.')
        print("\nThis took %s seconds." % (time.time() - start_time))
        print('-'*40)
        return True
    return False


def print_column_value_counts(df, column, label):
    """Prints value counts for a column if it exists."""
    if column in df.columns:
        print(f'{label}:')
        print(df[column].value_counts())
    else:
        print(f'{label} data is not available for this dataset.')

def get_filters():
    """
    Asks user to specify a city, month, and day to analyze.

    Returns:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    """
    print('Hello! Let\'s explore some US bikeshare data!')
    available_cities = get_available_cities() or list(CITY_DATA.keys())
    city_prompt = ', '.join(available_cities)

    while True:
        city = input(
            'Please choose a city to analyze ({})\n'.format(city_prompt)
        ).strip().lower()
        if city in available_cities:
            break
        print('Invalid city. Please choose one of: {}.'.format(city_prompt))

    while True:
        month = input(
            'Please choose a month (all, january, february, march, april, may, june)\n'
        ).strip().lower()
        if month == 'all' or month in MONTHS:
            break
        print('Invalid month. Please enter all or a month from january to june.')

    while True:
        day = input(
            'Please choose a day of week (all, monday, tuesday, wednesday, thursday, friday, saturday, sunday)\n'
        ).strip().lower()
        if day == 'all' or day in DAYS:
            break
        print('Invalid day. Please enter all or a valid day of the week.')


    print('-'*40)
    return city, month, day


def load_data(city, month, day):
    """
    Loads data for the specified city and filters by month and day if applicable.

    Args:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    Returns:
        df - Pandas DataFrame containing city data filtered by month and day
    """
    file_path = os.path.join(BASE_DIR, CITY_DATA[city])
    df = pd.read_csv(file_path)

    df['Start Time'] = pd.to_datetime(df['Start Time'])
    df['month'] = df['Start Time'].dt.month
    df['day_of_week'] = df['Start Time'].dt.day_name().str.lower()
    df['hour'] = df['Start Time'].dt.hour

    if month != 'all':
        month_index = MONTHS.index(month) + 1
        df = df[df['month'] == month_index]

    if day != 'all':
        df = df[df['day_of_week'] == day]


    return df


def time_stats(df):
    """Displays statistics on the most frequent times of travel."""

    print('\nCalculating The Most Frequent Times of Travel...\n')
    start_time = time.time()

    if handle_empty_df(df, start_time):
        return

    common_month = MONTHS[int(df['month'].mode()[0]) - 1].title()
    print('Most common month:', common_month)

    common_day = df['day_of_week'].mode()[0].title()
    print('Most common day of week:', common_day)

    common_start_hour = int(df['hour'].mode()[0])
    print('Most common start hour:', common_start_hour)

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def station_stats(df):
    """Displays statistics on the most popular stations and trip."""

    print('\nCalculating The Most Popular Stations and Trip...\n')
    start_time = time.time()

    if handle_empty_df(df, start_time):
        return

    common_start_station = df['Start Station'].mode()[0]
    print('Most commonly used start station:', common_start_station)

    common_end_station = df['End Station'].mode()[0]
    print('Most commonly used end station:', common_end_station)

    common_trip = (df['Start Station'] + ' -> ' + df['End Station']).mode()[0]
    print('Most frequent trip:', common_trip)

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def trip_duration_stats(df):
    """Displays statistics on the total and average trip duration."""

    print('\nCalculating Trip Duration...\n')
    start_time = time.time()

    if handle_empty_df(df, start_time):
        return

    total_travel_time = df['Trip Duration'].sum()
    print('Total travel time:', total_travel_time)

    mean_travel_time = df['Trip Duration'].mean()
    print('Mean travel time:', mean_travel_time)

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def user_stats(df):
    """Displays statistics on bikeshare users."""

    print('\nCalculating User Stats...\n')
    start_time = time.time()

    if handle_empty_df(df, start_time):
        return

    print_column_value_counts(df, 'User Type', 'User Types')

    print_column_value_counts(df, 'Gender', '\nGender Counts')

    if 'Birth Year' in df.columns:
        birth_years = df['Birth Year'].dropna()
        if not birth_years.empty:
            print('\nBirth Year Stats:')
            print('Earliest birth year:', int(birth_years.min()))
            print('Most recent birth year:', int(birth_years.max()))
            print('Most common birth year:', int(birth_years.mode()[0]))
        else:
            print('\nBirth Year data is not available for this dataset.')
    else:
        print('\nBirth Year data is not available for this dataset.')

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def main():
    while True:
        city, month, day = get_filters()
        df = load_data(city, month, day)

        time_stats(df)
        station_stats(df)
        trip_duration_stats(df)
        user_stats(df)

        restart = input('\nWould you like to restart? Enter yes or no.\n')
        if restart.lower() != 'yes':
            break


if __name__ == "__main__":
    main()
