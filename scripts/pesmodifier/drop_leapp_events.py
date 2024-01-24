#!/usr/bin/python3

import json

PES_FILENAME = 'pes-events.json'
LEAPP_PACKAGES = {
    'leapp',
    'python2-leapp',
    'python3-leapp',
    'snactor',
    'leapp-deps',
    'leapp-upgrade-el7toel8',
    'leapp-upgrade-el7toel8-deps',
    'leapp-upgrade-el8toel9',
    'leapp-upgrade-el8toel9-deps',
    'cockpit-leapp'
}

def load_data(fname):
    with open(fname, 'r') as fp:
        return json.load(fp)


def save_data(fname, data):
    with open(fname, 'w') as fp:
        json.dump(data, fp, indent=0)


def is_leapp_event(event):
    """
    Return True is the PES event is related to upgrade tooling packages
    """
    pkgs = (event.get('in_packageset') or {}).get('package', [])
    pkgs += (event.get('out_packageset') or {}).get('package', [])
    pkg_names = {i['name'] for i in pkgs}
    result = bool(pkg_names & LEAPP_PACKAGES)
    if result:
        print("Dropping event ID ({}) for:".format(event['id']), pkg_names)
    return result


def main():
    data = load_data(PES_FILENAME)
    data['packageinfo'] = [event for event in data['packageinfo'] if not is_leapp_event(event)]
    save_data(PES_FILENAME, data)


if __name__ == "__main__":
    main()

