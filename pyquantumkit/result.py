# result.py
#    2026/11/27
#    Author: Peixun Long
#    Computing Center, Institute of High Energy Physics, CAS

from pyquantumkit.classical.common import substring, extract_key
import copy

def total_shots(count_result : dict|list) -> int:
    """
    Get the total shots from the result of counts
    """
    if isinstance(count_result, dict):
        return sum(count_result.values())
    elif isinstance(count_result, list):
        return sum(entry[1] for entry in count_result)
    raise ValueError(f"{count_result} is not a valid running result.")

def reverse_endianness(raw_result : dict|list) -> dict|list:
    """
    Reverse the endianness of 0/1 strings in raw results, returning a new list/dict
    """
    try:
        if isinstance(raw_result, dict):
            return {str01[::-1] : freq for str01, freq in raw_result.items()}
        elif isinstance(raw_result, list):
            return [(str01[::-1], freq) for str01, freq in raw_result]
    except KeyError:
        raise ValueError(f"{raw_result} is not a valid RAW result (0/1 strings).")
    raise ValueError(f"{raw_result} is not a valid running result.")


def counts_to_proportions(count_result : list|dict) -> list|dict:
    """
    Convert the results of counts into the results of proportions, returning a new list/dict

    e.g.
    {'00': 234, '01'}
    """
    total = total_shots(count_result)
    if isinstance(count_result, dict):
        return {val : count / total for val, count in count_result.items()}
    elif isinstance(count_result, list):
        return [(val, count / total) for val, count in count_result]

def proportions_to_counts(proportion_result : list|dict, total_shots : int) -> list|dict:
    """
    Convert the results of proportions into the results of counts, returning a new list/dict
    """
    if isinstance(proportion_result, dict):
        return {val : round(prob * total_shots) for val, prob in proportion_result.items()}
    elif isinstance(proportion_result, list):
        return [(val, round(prob * total_shots) ) for val, prob in proportion_result]


def sort_by_frequency(result : list|dict, inplace : bool = False) -> list:
    """
    Sort the list/dict of running result by frequency (counts or proportions)

        result  : (list or dict) the initial result
        inplace : (bool, default False) inplace operation?
                 NOTE: this parameter is active only when result is a list

    Return -> a new list about sorted result (if result is a dict or inplace=False)
              the inplace sorted result (if result is a list and inplace=True)
    """
    listed = None
    if isinstance(result, dict):
        listed = list(result.items())
    elif isinstance(result, list):
        listed = result if inplace else copy.copy(result)
    else:
        raise ValueError(f"{result} is not a valid running result.")
    listed.sort(key = lambda l : l[1], reverse = True)
    return listed

def highlight_top_k_frequency(result : list|dict, k : int, others = "others") -> list:
    """
    Highlight the top-k-frequency entries, merging the remaining results as an "others" entry

        result : (list or dict) the initial result
        k      : (int) how many entries to display
        other  : the identifier (key) of other items, default "others"
                 if others = None, do not show the "others" item

    Return -> a new list about the highlighted results
    """
    if k <= 0:
        return []
    sortedlist = sort_by_frequency(result)
    if len(sortedlist) <= k:
        return sortedlist
    first_k = sortedlist[:k]
    rest = sortedlist[k:]
    otherfreq = sum(entry[1] for entry in rest)
    if others is not None:
        first_k.append((others, otherfreq))
    return first_k


def view_qubits(raw_result : dict|list, indexlist : list[int], protocol : str) -> dict|list:
    """
    View the frequency results of a subset of qubits

        raw_result : the dict or list about raw results (0/1 strings)
        indexlist  : (list[int]) the qubits' indexes to view
        protocol   : 'l' or 'r', the protocol to read the results

        e.g. raw_result = {'00' : 5, '01' : 6, '10' : 7, '11' : 8}
             indexlist = [0]
             protocol = 'l'
          -> {'0' : 11, '1' : 15}

        e.g. raw_result = {'00' : 5, '01' : 6, '10' : 7, '11' : 8}
             indexlist = [1]
             protocol = 'l'
          -> {'0' : 12, '1' : 14}
    """
    from_right = True if protocol.lower() == 'r' else False
    if isinstance(raw_result, dict):
        if not indexlist:
            return {}
        ret = {}
        for str01 in raw_result:
            substr = substring(str01, indexlist, from_right)
            if substr in ret:
                ret[substr] += raw_result[str01]
            else:
                ret[substr] = raw_result[str01]
        return ret
    
    elif isinstance(raw_result, list):
        if not indexlist:
            return []
        sum_list = []
        for str01, freq in raw_result:
            substr = substring(str01, indexlist, from_right)
            for item in sum_list:
                if item[0] == substr:
                    item[1] += freq
                    break
            else:
                sum_list.append([substr, freq])
        return [(r, t) for r, t in sum_list]
    
    else:
        raise ValueError(f"{raw_result} is not a valid running result.")

def view_qvars(interpreted_result : list, qvarlist : list[str]) -> list:
    """
    View the frequency results of a subset of quantum variables.

        interpreted_result : the list about interpreted results
        qvarlist : (list[str]) the name list about quantum variables to view

        e.g.
        interpreted_result = [({'qnum1': 58, 'qnum2': 19}, 252),
                              ({'qnum1': 44, 'qnum2': 7}, 261),
                              ({'qnum1': 58, 'qnum2': 7}, 259),
                              ({'qnum1': 44, 'qnum2': 19}, 252)]
        qvarlist = ['qnum1']
        
        Return: [({'qnum1' : 58}, 511),
                 ({'qnum1' : 44}, 513)]
    """
    if isinstance(interpreted_result, list):
        if not qvarlist:
            return []
        sum_list = []
        for res, freq in interpreted_result:
            subres = extract_key(res, qvarlist)
            for item in sum_list:
                if item[0] == subres:
                    item[1] += freq
                    break
            else:
                sum_list.append([subres, freq])
        return [(r, t) for r, t in sum_list]
    else:
        raise ValueError(f"{interpreted_result} is not a valid running result.")
