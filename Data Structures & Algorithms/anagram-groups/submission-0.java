class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        //empty strs
        if(strs== null || strs.length==0){
            return new ArrayList<>();
        }

        //using Hashmap 
        Map<String, List<String>> map = new HashMap<>();
        for(String s : strs){
            char[] characters = s.toCharArray();
            Arrays.sort(characters);
            String key = new String(characters);
            map.computeIfAbsent(key , k->new ArrayList<>()).add(s);
        }
        
        return new ArrayList<>(map.values());
    }
}
