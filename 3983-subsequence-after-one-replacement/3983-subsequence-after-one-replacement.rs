
impl Solution {
    pub fn can_make_subsequence(s: String, t: String) -> bool {
        let s: Vec<char> = s.chars().collect();
        let t: Vec<char> = t.chars().collect();

        let n = s.len();
        let m = t.len();

        if n > m {
            return false;
        }

        let mut left = vec![0; n + 1];
        let mut right = vec![0; n + 1];

        // Match prefixes
        let mut j = 0;

        for i in 0..n {
            while j < m && s[i] != t[j] {
                j += 1;
            }

            if j == m {
                left[i + 1] = m + 1;
            } else {
                j += 1;
                left[i + 1] = j;
            }
        }

        // Match suffixes
        let mut j = m as isize - 1;
        right[n] = m as isize;

        for i in (0..n).rev() {
            while j >= 0 && s[i] != t[j as usize] {
                j -= 1;
            }

            if j < 0 {
                right[i] = -1;
            } else {
                right[i] = j;
                j -= 1;
            }
        }

        // Try replacing one character
        for i in 0..n {
            if (left[i] as isize) < right[i + 1] {
                return true;
            }
        }

        false
    }
}
